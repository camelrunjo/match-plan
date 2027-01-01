import re
A='\u0600-\u06ff'
RX=re.compile(f'[{A}](?:[{A}\\d .:!«»()\\-+/%·,]*[{A}.:؟!»)])?')
def segs(s): return RX.findall(s)
