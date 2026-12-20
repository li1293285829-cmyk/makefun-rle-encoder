import sys,re
d=sys.stdin.buffer.read().strip()
sys.stdout.write("".join(chr(c[0])+str(len(s)+1) for c,s in re.findall(rb"(.)(\1*)",d))+"\n")
