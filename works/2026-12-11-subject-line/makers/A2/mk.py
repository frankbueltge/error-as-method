import json,sys
d='/tmp/claude-0/-home-user/da1d4888-bf6e-507a-87ae-c93c82b1d129/scratchpad/makers/A2/'
lines=open(d+sys.argv[1]).read().rstrip('\n').split('\n')
assert len(lines)==30,len(lines)
json.dump([{"n":i+1,"message":l.replace('\\n','\n')} for i,l in enumerate(lines)],open(d+sys.argv[2],'w'),indent=2)
