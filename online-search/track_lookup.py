"""Read public 2bulu detail HTML only. No login, private API, or verification bypass."""
import re
from html.parser import HTMLParser
from urllib.parse import urlsplit, parse_qs, unquote, quote
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError

def track_id(raw):
    if not isinstance(raw,str) or len(raw)>1200: raise ValueError("정확한 两步路 상세 링크를 입력하세요.")
    v=urlsplit(raw)
    if v.scheme!='https' or v.hostname not in ('www.2bulu.com','2bulu.com') or v.username or v.password or v.port or v.fragment:
        raise ValueError("两步路 공식 HTTPS 상세 링크만 지원합니다.")
    if v.path in ('/track/track_detail.htm','/share/share_track.htm'):
        ids=parse_qs(v.query).get('trackId',[])
        if len(ids)!=1: raise ValueError("코스 ID가 없습니다.")
        ident=ids[0].replace(' ','+')
    else:
        m=re.fullmatch(r'/track/t-([^/]+)\.htm',v.path)
        if not m: raise ValueError("검색 목록 대신 코스 상세 링크를 입력하세요.")
        ident=m.group(1)
    for _ in range(2): ident=unquote(ident)
    if not re.fullmatch(r'[A-Za-z0-9+/=_-]{8,180}',ident): raise ValueError("유효한 코스 ID가 아닙니다.")
    return ident

class PublicHTML(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.parts=[];self.skip=0;self.in_title=False;self.title=[]
    def handle_starttag(self,tag,attrs):
        if tag in ('script','style','template','noscript'): self.skip+=1
        if tag=='title': self.in_title=True
        if not self.skip: self.parts.append(' ')
    def handle_endtag(self,tag):
        if tag in ('script','style','template','noscript') and self.skip: self.skip-=1
        if tag=='title': self.in_title=False
        if not self.skip:self.parts.append(' ')
    def handle_data(self,data):
        if not self.skip:
            self.parts.append(data)
            if self.in_title:self.title.append(data)

def extract(html):
    parser=PublicHTML();parser.feed(html)
    text=re.sub(r'\s+',' ',' '.join(parser.parts))
    if re.search(r'【\s*(驾车|骑行|水上|飞行)\s*】',text):raise ValueError("도보 코스만 지원합니다.")
    labels=[
        (r'总里程|总距离|全程里程',r'\d+(?:\.\d+)?\s*(?:km|公里|千米)', '总里程'),
        (r'运动耗时|运动用时|总耗时|全程耗时',r'\d{1,3}\s*:\s*\d{2}\s*:\s*\d{2}', '运动耗时'),
        (r'最高海拔|最高高度',r'-?\d+(?:\.\d+)?\s*(?:m|米)(?![a-zA-Z])', '最高海拔'),
        (r'累计爬升|累计上升|累计升高',r'\d+(?:\.\d+)?\s*(?:m|米)(?![a-zA-Z])','累计爬升')]
    outputs=[]
    for direction in (0,1):
        found=[]
        for label,value,standard in labels:
            pattern=rf'({value})\s*[:：]?\s*(?:{label})' if direction==0 else rf'(?:{label})\s*[:：]?\s*({value})'
            matches=re.findall(pattern,text,re.I)
            if len(matches)>1: found=None;break
            found.append(matches[0]+' '+standard if matches else '')
        if found is not None and all(found[:2]):outputs.append(found)
    if not outputs or len(outputs)>1 and outputs[0]!=outputs[1]:raise ValueError("공개 페이지에서 단일 코스의 거리·시간을 확인하지 못했습니다.")
    # Prefer only a title explicitly containing route text; generic site title is not a route.
    title=' '.join(parser.title).strip()
    title=re.split(r'[_|｜]两步路|[-–]两步路|\s+两步路',title,maxsplit=1)[0].strip(" -–_|｜")
    if not title or title in ('两步路','轨迹详情','两步路户外助手') or len(title)>100 or '两步路' in title or '验证' in title:
        title=''
    return '\n'.join((['【步行】 '+title] if title else [])+[x for x in outputs[0] if x])

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):return None

def lookup_track(raw):
    ident=track_id(raw)
    # A fixed host and canonical detail path only; no arbitrary URL requests.
    canonical='https://www.2bulu.com/track/track_detail.htm?trackId='+quote(ident,safe='')
    req=Request(canonical,headers={'Accept':'text/html','User-Agent':'JinhuaHiking/1.0'})
    try:
        with build_opener(NoRedirect()).open(req,timeout=20) as resp:
            if resp.headers.get_content_type()!='text/html':raise ValueError("코스 상세 HTML을 읽을 수 없습니다.")
            raw_html=resp.read(2_000_001)
            if len(raw_html)>2_000_000:raise ValueError("코스 상세 페이지가 너무 큽니다.")
            text=raw_html.decode(resp.headers.get_content_charset() or 'utf-8',errors='replace')
    except HTTPError as exc:
        raise ValueError("两步路 페이지에 직접 접근할 수 없습니다. 상세정보를 복사해 주세요.") from exc
    return {'url':canonical,'text':extract(text)}
