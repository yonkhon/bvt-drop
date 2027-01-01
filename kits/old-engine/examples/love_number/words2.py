# narration word timings from ElevenLabs scribe (tags removed); times in the raw narrator file
RAW="""In .08 .24|this .36 .48|town, .68 1.28|everyone 1.36 1.76|has 1.84 1.92|a 2.0 2.04|number 2.08 2.32|above 2.4 2.64|their 2.72 2.88|head. 3.0 3.76|Everyone 3.96 4.16|says 4.24 4.4|it's 4.44 4.56|how 4.64 4.72|many 4.8 4.88|people 4.96 5.2|love 5.28 5.44|you. 5.52 5.92|My 6.24 6.4|sister's 6.44 6.8|is 6.88 6.96|forty-one. 7.04 8.0|Even 8.12 8.24|the 8.32 8.4|mailman 8.52 8.88|has 9.0 9.12|twelve. 9.2 10.0|Mine? 10.08 11.04|Zero. 11.76 11.92|Kids 12.48 12.72|at 12.76 12.8|school 12.88 13.12|point 13.28 13.52|at 13.6 13.68|it. 13.76 14.24|So 14.32 14.4|I 14.48 14.56|stopped 14.68 14.8|talking 14.88 15.12|to 15.2 15.28|them. 15.36 15.92|I 16.6 16.64|stopped 16.72 16.96|talking 17.0 17.28|to 17.32 17.36|everyone. 17.44 18.4|On 18.48 18.56|my 18.64 18.72|birthday, 18.96 19.44|my 19.52 19.6|sister 19.64 19.92|knocked 20.0 20.16|on 20.24 20.32|my 20.4 20.48|door 20.56 20.64|with 20.72 20.8|a 20.84 20.88|cake. 20.96 21.6|I 21.74 21.76|told 21.8 22.0|her 22.04 22.08|to 22.16 22.24|go 22.32 22.4|away. 22.48 23.28|She 23.36 23.52|left 23.6 23.68|it 23.76 23.84|there 23.92 24.0|anyway, 24.12 24.8|with 24.88 24.96|a 25.04 25.08|note. 25.12 25.84|And 26.48 26.56|for 26.64 26.72|the 26.8 26.88|first 26.96 27.2|time... 27.28 28.24|I 28.32 28.4|said 28.48 28.56|it 28.64 28.72|back. 28.92 29.2|I 29.68 29.76|love 29.84 30.0|you 30.08 30.24|too. 30.4 30.64|My 31.12 31.2|number 31.32 31.44|flickered. 31.6 32.32|One. 33.08 33.48|It 33.81 33.84|was 33.92 34.0|never 34.08 34.24|counting 34.32 34.64|how 34.72 34.8|many 34.88 34.96|people 35.04 35.28|love 35.44 35.6|you. 35.68 36.24|It 36.32 36.4|counts 36.52 36.64|how 36.72 36.8|many 36.88 36.96|people 37.04 37.36|YOU 37.52 37.68|love. 37.76 38.4|I 38.48 38.64|ran 38.76 38.88|downstairs 39.04 39.44|and 39.52 39.6|hugged 39.64 39.84|my 39.92 40.08|mum. 40.12 40.64|Two. 40.97 41.36"""
import json,os
N=[(w,float(a),float(b)) for w,a,b in (x.split() for x in RAW.split('|'))]
CUTA=25.86;CUTB=32.96;VOICE=None
_J=os.path.join(os.path.dirname(os.path.abspath(__file__)),'words.json')
if os.path.exists(_J):
    _d=json.load(open(_J));N=[tuple(w) for w in _d['words']];CUTA=_d['cutA'];CUTB=_d['cutB'];VOICE=_d['voice']
LEAD=.35
GAPA=4.6    # opened after "note." for the note close-up (+ sister's voice if we get it)
GAPB=.75    # held after the gasp, before "One."
VEND=N[-1][2]
def g(t):return LEAD+t+(GAPA if t>=CUTA else 0.)+(GAPB if t>=CUTB else 0.)
SIS_T0=LEAD+CUTA+.3
TOTAL=round(g(VEND)+2.9,3)
def wt(word,n=0):
    m=[w for w in N if w[0].strip('.,!?').lower()==word.lower()];return g(m[n][1])
def we(word,n=0):
    m=[w for w in N if w[0].strip('.,!?').lower()==word.lower()];return g(m[n][2])
