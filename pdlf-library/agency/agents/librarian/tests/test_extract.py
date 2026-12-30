import subprocess,os,shutil,yaml,sys
X='/mnt/c/mybizz/scripts/extract.py'; T=os.environ['TMPDIR']+'/xt'; shutil.rmtree(T,ignore_errors=True); os.makedirs(T)
F31='C:\\dev\\project-library-global\\shared-features\\shared-f-031\\specification.md'
LEX='/mnt/c/dev/project-library-global/specifications-global/spec-search-lexicon.md'
SRC='/mnt/c/temp/extract-test'; os.makedirs(SRC,exist_ok=True)
bad=0
def run(*a): return subprocess.run([sys.executable,X,*a],capture_output=True,text=True)
def say(name,ok,out=''):
    global bad
    print(('ok   ' if ok else 'WRONG ')+name+('' if ok else '\n'+out)); bad+=not ok
def lst(d,n='l.yaml'):
    p=T+'/'+n; yaml.safe_dump(d,open(p,'w')); return p
E=T+'/e.md'
good={'request':'Refund on cancellation','passages':[{'from':F31,'heading':'1.6 Reschedule and cancel','why':'the refund'},{'from':LEX,'heading':'## The method','lines':'15-16','why':'search'}],
 'conflicts':[{'between':[F31+' > 1.6 Reschedule and cancel',LEX],'what':'they differ: the first says A'}],'left_out':[{'document':LEX+' > Types','why':'not about refunds'}],'no_source':[{'question':'What colour is Monday?','looked':['catalogue: colour, Monday']}]}
r=run('make',lst(good),E); say('make a good extract',r.returncode==0 and 'RIGHT  2' in r.stdout,r.stdout+r.stderr); g=open(E).read(); print(r.stdout[:900])
src=open('/mnt/c/dev/project-library-global/shared-features/shared-f-031/specification.md').read(); a=g.index('~~~~\n')+5; b=g.index('\n~~~~',a); say('text is in the source',g[a:b] in src)
def tamper(name,f,word):
    p=T+'/t.md'; open(p,'w').write(f(g)); r=run('check',p); say(name,r.returncode==1 and word in r.stdout,r.stdout+r.stderr)
def swap(x,y): return lambda t:(t.replace(x,y,1) if x in t else 1/0)
w=g[a:b].split('\n')[2] if len(g[a:b].split('\n')[2])>5 else g[a:b].split('\n')[4]
tamper('one letter changed in a passage',swap(w,w[:-2]+'X'+w[-1:]),'something else')
tamper('a line removed from a passage',swap(w+'\n',''),'something else')
tamper('own words added after a passage',swap('\n~~~~\n\n','\n~~~~\n\nIn short: refunds are always given.\n\n'),'did not write')
tamper('own section added',lambda t:t+'\n## Summary\n\n- all is well\n','did not write')
tamper('heading that does not exist',swap('1.6 Reschedule and cancel\n\nLines','1.7 Reschedule\n\nLines'),'no heading')
tamper('address that does not exist',swap('shared-f-031','shared-f-931'),'no such document')
tamper('lines moved',swap('Lines 15 to 16','Lines 16 to 17'),'something else')
def refuse(name,d,word):
    p=T+'/n.md'; r=run('make',lst(d),p); say(name,r.returncode!=0 and word in r.stdout and not os.path.exists(p),r.stdout+r.stderr)
P=lambda **k:{'request':'x','passages':[dict({'from':F31,'heading':'1.6 Reschedule and cancel','why':'y'},**k)]}
refuse('empty answer',{'request':'x'},'an answer is'); refuse('no request',{'passages':good['passages']},'request')
refuse('unknown heading',P(heading='Refunds galore'),'no heading'); refuse('lines outside the section',P(lines='1-3'),'no heading'); refuse('lines past the end',P(lines='5-99999'),'not in the file')
refuse('no reason',P(why=''),'missing'); refuse('invented document',P(**{'from':'C:\\dev\\nowhere.md'}),'no such document'); refuse('a file outside Mybizz',P(**{'from':'/etc/passwd'}),'not in a Mybizz'); refuse('secret place',P(**{'from':'C:\\data-mybizz-mgt\\access-info\\access-info.md'}),'never a source')
refuse('conflict with one side',dict(good,conflicts=[{'between':[LEX],'what':'x'}]),'at least two'); refuse('no source without where looked',{'request':'x','no_source':[{'question':'q'}]},'looked is missing'); refuse('own part added',dict(good,summary='x'),'not a part')
def odd(name,text,d,want):
    open(SRC+'/o.md','w',newline='').write(text); p=T+'/o-extract.md'; r=run('make',lst(dict({'request':'x'},passages=[dict({'from':SRC+'/o.md','why':'y'},**d)])),p); say(name,(r.returncode==0 and want in open(p).read()) if want else r.returncode==1,r.stdout+r.stderr)
print('-- odd sources (in C:\\temp, so refused as a place first)'); odd('a source in the temporary folder is refused','# A\n\ntext\n',{'heading':'A'},'')
r=run('make',lst({'request':'x','no_source':[{'question':'Who is Zorp?','looked':['catalogue: Zorp']}]}),T+'/none.md'); say('no source alone',r.returncode==0,r.stdout+r.stderr)
r=run('add',lst({'request':'More','passages':[{'from':LEX,'heading':'The words','why':'words'}]}),E); say('add to an extract',r.returncode==0 and 'RIGHT  3' in r.stdout,r.stdout+r.stderr)
open(T+'/fm.md','w').write('---\ntitle: "x"\ndoc-id: "mb-12345678"\n---\n\n'+g); r=run('check',T+'/fm.md'); say('front matter written at the save',r.returncode==0,r.stdout+r.stderr)
r=run('make',lst({'request':'x','passages':[{'from':'C:\\pdlf\\pdlf-library\\agency\\agency-config.md','heading':'Files','why':'a table'},{'from':'C:\\mybizz\\mybizz-config-docs\\cupcake\\cupcake-reference.md','heading':'mg-grant / mg-revoke — cross-project access','why':'a code block'},{'from':'C:\\mybizz\\scripts\\mb-doc-check.sources','lines':'1-4','why':'not a document'}]}),T+'/odd.md'); say('table, code block and a file without headings',r.returncode==0,r.stdout+r.stderr)
r=run('make',lst({'request':'x','passages':[{'from':F31,'lines':'60-61','why':'no heading given'},{'from':LEX,'lines':'1-3','why':'before any heading'}]}),T+'/h.md'); say('the heading is found from the lines',r.returncode==0 and '> 1.6 Reschedule and cancel, lines 60 to 61' in r.stdout and 'spec-search-lexicon.md, lines 1 to 3' in r.stdout,r.stdout+r.stderr)
refuse('neither heading nor lines',{'request':'x','passages':[{'from':F31,'why':'y'}]},'give the heading')
TR='/mnt/c/dev/project-library-global/specifications-global/spec-translation.md'
def part(): return open(T+'/task.md').read().partition('## On the reading list and not quoted')[2]
r=run('make',lst({'request':'x','task':'35 mb-1-fda app1 --ticket 05','passages':[{'from':LEX,'lines':'15-16','why':'y'}],'left_out':[{'document':'/mnt/c/dev/dev-mb-1-fda/mb-1-fda-project-library/docs-local/DESIGN.md','why':'z'}]}),T+'/task.md'); say('a listed document that is not quoted is named; one left out is not',r.returncode==0 and 'spec-translation.md' in part() and 'DESIGN.md' not in part(),r.stdout+r.stderr)
r=run('add',lst({'request':'x','passages':[{'from':TR,'lines':'74','why':'y'}]}),T+'/task.md'); say('a document quoted later leaves that list',r.returncode==0 and 'spec-translation.md' not in part() and 'spec-security.md' in part(),r.stdout+r.stderr)
refuse('a task that does not exist',{'request':'x','task':'99 nowhere app1','passages':[{'from':LEX,'lines':'15-16','why':'y'}]},'no reading list')
K=T+'/x-e35-app1-task-01-extract.md'; r=run('make',lst(good),K); say('an extract of a task without its reading list',r.returncode==1 and "'task' is missing" in r.stdout and not os.path.exists(K),r.stdout+r.stderr)
r=run('make',lst(dict(good,task='35 mb-1-fda app1 --ticket 05')),K); say('an extract of a task with it',r.returncode==0 and 'spec-translation.md' in r.stdout,r.stdout+r.stderr)
g=open(K).read(); open(K,'w').write(g.replace('- Task: 35 mb-1-fda app1 --ticket 05\n','')); r=run('check',K); say('the task line taken out',r.returncode==1,r.stdout)
# the save program changes nothing in an extract but its front matter
import importlib.util; sys.dont_write_bytecode=True
S=importlib.util.spec_from_file_location('mdc','/mnt/c/mybizz/scripts/mb-doc-check.py'); mdc=importlib.util.module_from_spec(S); sys.modules['mdc']=mdc; S.loader.exec_module(mdc)
W='see /mnt/c/dev/project-library-global/specifications-global/spec-translation.md, [[spec-translation]], `C:\\dev\\project-library-global\\specifications-global\\spec-ui-standards.md` and specifications-global/spec-ui-standards.md or [this]('+LEX+')'
r=run('make',lst({'request':'What does '+F31+' say','passages':[{'from':F31,'heading':'1.6 Reschedule and cancel','why':W}],'conflicts':[{'between':[F31+' > 1.6 Reschedule and cancel',LEX],'what':W}],'left_out':[{'document':LEX,'why':W}],'outdated':[{'document':LEX+' > Types','what':W}],'no_source':[{'question':W,'looked':[W]}]}),T+'/save.md'); s=open(T+'/save.md').read()
say('paths of every form in every part',r.returncode==0,r.stdout+r.stderr)
def loose(s): return [m[0] for rx in (mdc.WIKI_RE,mdc.PLAIN_RE,mdc.ABS_START,mdc.REL_PATH) for m in rx.finditer(s) if not mdc._in(mdc.protected_ranges(s),m.start())]
say('control: the same text outside an extract is found',len(loose(W))>=4 and loose('see '+F31),str(loose(W)))
say('nothing the save program could turn into a link stands outside code',not loose(s),str(loose(s)[:3]))
F='---\ntitle: "x"\ndoc-id: "mb-12345678"\n---\n'; open(T+'/save.md','w').write(F+s); r=run('add',lst({'request':'More','passages':[{'from':LEX,'heading':'The words','why':'words'}]}),T+'/save.md'); say('an extract added to keeps its front matter',r.returncode==0 and open(T+'/save.md').read().startswith(F+'# Extract'),r.stdout+r.stderr)
# saved extracts, in a project made for the test and removed after it
PR='/mnt/c/dev/dev-zz-extract-test'; LIB=PR+'/zz-extract-test-project-library'; assert not os.path.exists(PR)
try:
    os.makedirs(LIB+'/pdlf-outputs/c23'); os.makedirs(LIB+'/pdlf-outputs/d33'); DOC=LIB+'/rule.md'
    RULES='# Rules\n\n## Refunds\n\nA client gets the money back within five days.\n\n## Rooms\n\nA room holds one meeting at a time.\n'
    open(DOC,'w').write(RULES)
    K1=LIB+'/pdlf-outputs/c23/librarian/zz-c23-app1-question-refund-extract.md'
    r=run('make',lst({'request':'When is money refunded','passages':[{'from':DOC,'heading':'Refunds','why':'the refund'},{'from':DOC,'heading':'Rooms','why':'the room'}],'no_source':[{'question':'Refund in cash','looked':['catalogue: cash']}]}),K1); say('the librarian folder is made with the first extract',r.returncode==0 and os.path.exists(K1),r.stdout+r.stderr)
    r=run('make',lst({'request':'x','passages':[{'from':DOC,'heading':'Rooms','why':'y'}]}),LIB+'/pdlf-outputs/nowhere/librarian/a-extract.md'); say('no folder for a step that does not exist',r.returncode!=0 and not os.path.exists(LIB+'/pdlf-outputs/nowhere'),r.stdout+r.stderr)
    see=lambda *w: run('saved','zz-extract-test',*w).stdout
    o=see('drones','/','refunded','money'); say('found from another step, by other forms of the words',K1 in o and o.count('STANDS')==2 and 'SEARCH AGAIN' in o,o)
    o=see('telephone','numbers'); say('another subject finds nothing',K1 not in o and 'No saved extract' in o,o)
    open(DOC,'w').write('---\ntitle: "rule"\n---\n'+RULES); o=see('refund'); say('a text that only moved still stands, at its new lines',o.count('STANDS')==2 and 'lines 6-8' in o,o)
    open(DOC,'w').write(RULES.replace('five','ten')); o=see('refund'); say('a changed rule is named, the other stands',o.count('CHANGED')==1 and o.count('STANDS')==1 and 'something else now' in o,o)
    os.remove(DOC); o=see('refund'); say('a document that is gone',o.count('CHANGED')==2 and 'is gone' in o,o); open(DOC,'w').write(RULES)
    r=run('make',lst({'request':'x','passages':[{'from':K1,'heading':'Request','why':'y'}]}),T+'/c.md'); say('a saved extract is never a source',r.returncode==1 and 'never a source' in r.stdout,r.stdout+r.stderr)
    s=open(K1).read(); open(K1,'w').write(s.replace('five','six')); o=see('refund'); say('a tampered passage does not stand',o.count('CHANGED')==1,o)
    open(K1,'w').write(s+'\nOwn words.\n'); o=see('refund'); say('own words in a saved extract make it unusable','NOT USABLE' in o,o)
    r=run('saved','../x','a'); say('a project that is no project',r.returncode==2,r.stdout)
finally:
    shutil.rmtree(PR)
shutil.rmtree(SRC); print('WRONG:',bad)
