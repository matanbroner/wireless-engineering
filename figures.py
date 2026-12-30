"""Original, inline vector drawings for the book. All coordinates use a 400-unit page."""
from html import escape
from math import atan2, cos, exp, hypot, log10, pi, radians, sin, sqrt

ink, soft, faint = 'currentColor', 'var(--quiet)', 'var(--table)'
blue, rust, paper = 'var(--links)', 'var(--ochre)', 'var(--bg)'
turn = 2*pi
drawings = {}


def drawing(title):
    def register(fn):
        fn.title = title
        drawings[fn.__name__] = fn
        return fn
    return register


def num(x):
    return str(round(float(x), 2)).removesuffix('.0')


class Plate:
    def __init__(self):
        self.parts = []

    def tag(self, name, body='', **attrs):
        at = ' '.join(f'{k.replace("_","-")}="{escape(str(v))}"'
                      for k,v in attrs.items() if v is not None)
        self.parts.append(f'<{name} {at}>{body}</{name}>' if body else f'<{name} {at}/>')

    def text(self, x, y, label, c=ink, anchor='middle', size=14, bold=False):
        self.tag('text', escape(str(label)), x=num(x), y=num(y), fill=c, text_anchor=anchor,
                 font_size=size, font_weight='bold' if bold else None)

    def path(self, points, c=blue, w=2, dash=None, fill='none', opacity=None):
        pts = ' '.join(num(x)+','+num(y) for x,y in points)
        self.tag('polyline', points=pts, fill=fill, stroke=c, stroke_width=w,
                 stroke_dasharray=dash, opacity=opacity)

    def line(self, x, y, a, b, c=soft, w=1.2, dash=None):
        self.path([(x,y),(a,b)], c,w,dash)

    def arrow(self, x,y,a,b,c=blue,w=2,head=8):
        ang = atan2(b-y,a-x)
        self.line(x,y,a,b,c,w)
        self.path([(a-head*cos(ang+t),b-head*sin(ang+t)) for t in (-.46,0,.46)]
                  +[(a,b)],'none',0,fill=c)

    def box(self, x,y,w,h,c=blue,tint=.12,edge=1):
        self.tag('rect', x=num(x),y=num(y),width=num(w),height=num(h),fill=c,
                 fill_opacity=tint,stroke=c,stroke_width=edge)

    def dot(self,x,y,r=3.6,c=blue,fill=None):
        self.tag('circle',cx=num(x),cy=num(y),r=num(r),stroke=c,stroke_width=1.5,fill=fill or c)

    def plot(self,x1,x2,fn,c=blue,w=2,dash=None,n=128):
        self.path([(x,fn(x)) for x in (x1+(x2-x1)*i/n for i in range(n+1))],c,w,dash)

    def axes(self,x,y,r,labels=('I','Q')):
        self.arrow(x-r,y,x+r,y,soft,1,6)
        self.arrow(x,y+r,x,y-r,soft,1,6)
        self.text(x+r-4,y+16,labels[0],soft)
        self.text(x-11,y-r+10,labels[1],soft)

    def span(self,x,a,y,label,c=soft,dy=-8):
        for side in (x,a):
            self.line(side,y-4,side,y+4,c)
        self.line(x,y,a,y,c)
        self.text((x+a)/2,y+dy,label,c)

    def cells(self,x,y,items,w,h,colors,fs=14):
        for j,label in enumerate(items):
            c = colors[j] if isinstance(colors,list) else colors
            self.box(x+j*w,y,w-1,h,c,.1 if c==soft else .14,.85)
            if label!='':
                self.text(x+(j+.5)*w,y+h/2+5,label,c,size=fs,bold=True)


def figure(key, chapter, index, caption):
    p = Plate()
    h,alt = drawings[key](p)
    label = f'Figure {chapter}.{index}' if chapter else 'Overview'
    tag = f'fig-{key.replace("_","-")}'
    return (f'<figure class="plate" id="{tag}"><svg role="img" aria-label="{escape(alt)}" '
            f'viewBox="0 0 400 {h}" stroke-linejoin="round" stroke-linecap="round">'
            + ''.join(p.parts) + '</svg><figcaption>'
            + f'<a href="#{tag}">{label}</a> &ensp;{escape(caption)}</figcaption></figure>')

@drawing('One upload from bytes to radio waves and back')
def uplink(p):
    for x,y,title,desc in [(14,17,'Phone','Bytes waiting'),(229,17,'Base station','Bytes accepted')]:
        p.text(x+76,y,title,ink,bold=True)
        p.text(x+76,y+26,desc)
    p.arrow(90,54,90,76)
    p.arrow(305,76,305,54)
    for x,top,low in [(14,'Read the bits','Drive the antenna'),(229,'Recover the bits','Measure voltage')]:
        p.box(x,80,152,60,blue,.06)
        p.text(x+76,102,top,blue)
        p.text(x+76,127,low,blue)
    p.arrow(90,140,90,179)
    p.arrow(305,179,305,140)
    p.text(197,160,'Radio path',rust,bold=True)
    p.line(90,198,305,198,faint)
    p.plot(90,304,lambda x:198-(22-16*(x-90)/214)*cos((x-90)*.33),rust)

    return 222,'Data at the phone becomes a waveform. A base station measures that waveform and attempts to recover the data.'


@drawing('Sending four bits by switching a radio on and off')
def four_bits(p):
    x,w=24,88
    for i,bit in enumerate([1,0,1,1]):
        start=x+i*w
        p.text(start+w/2,21,bit,ink,size=17,bold=True)
        p.line(start,30,start,111,faint,1,'4 4')
        p.line(start,70,start+w,70,faint,1)
        p.plot(start,start+w,lambda u:70-30*bit*sin(turn*3*(u-start)/w),blue,2,n=72)
    p.line(x+4*w,30,x+4*w,111,faint,1,'4 4')
    p.span(x,x+w,120,'1 µs',rust,18)
    p.arrow(162,124,364,124,soft,1.2)
    p.text(254,144,'Time',soft)
    return 152,'A voltage recorded over four equal intervals. Three cycles in the first microsecond, silence in the second, then six continuous cycles over the last two microseconds. The bits are one, zero, one, one.'


@drawing('Counting cycles over the same length of time')
def cycles(p):
    x,w=27,346
    for i,(n,a,label) in enumerate([(2,23,'2 MHz'),(4,23,'4 MHz'),(4,11.5,'4 MHz, half the amplitude')]):
        y=54+85*i
        p.text(x,y-31,label,ink,'start',15,True)
        p.line(x,y,x+w,y,faint)
        p.line(x,y-25,x,y+25,soft)
        p.line(x+w,y-25,x+w,y+25,soft)
        for j in range(1,n):
            u=x+w*j/n
            p.line(u,y-24,u,y+24,faint,1,'3 3')
        p.plot(x,x+w,lambda u:y-a*sin(turn*n*(u-x)/w),blue if not i else rust,2.2,n=144)
    p.span(x,x+w,260,'1 microsecond',soft,21)
    return 290,'The three voltage traces cover one microsecond each. The first has two cycles. The other two have four cycles, even though the last wave is half as tall.'


@drawing('Moving a band and making it wider')
def bands(p):
    x,w=44,154
    for j in range(3):
        xx=x+j*w
        p.line(xx,34,xx,201,faint,1,'3 3')
        p.text(xx,222,900+j,ink)
    for j,(start,width,title) in enumerate([(0,1,'Original band'),(1,1,'Shift the band'),(0,2,'Double the width')]):
        y=33+66*j
        p.text(x,y-9,title,ink,'start',15,True)
        p.box(x+w*start,y,w*width,28,blue if j<2 else rust,.1,1.5)
        p.text(x+w*(start+width/2),y+19,str(width)+' MHz',blue if j<2 else rust,bold=True)
    p.arrow(x,201,x+2*w+20,201,soft,1.2)
    p.text(200,246,'Frequency (MHz)',soft)
    return 255,'From 900 to 901 MHz is one megahertz wide. Moving both ends up by one puts the same width between 901 and 902. Keeping the lower end at 900 and moving the upper end to 902 doubles the width.'


@drawing('Sending four bits in two turns')
def together(p):
    x,w=64,154
    p.text(x+w/2,18,'First microsecond',ink,bold=True)
    p.text(x+w*1.5,18,'Second microsecond',ink,bold=True)
    for i in range(3):
        p.line(x+i*w,27,x+i*w,282,faint,1,'4 4')
    for j,(y,label,c) in enumerate([(77,'3 MHz',blue),(166,'4 MHz',rust),(248,'Sum',ink)]):
        p.text(x-6,y+5,label,c,'end',13,True)
        p.line(x,y,x+2*w,y,faint)
        for i in (0,1):
            start=x+i*w
            if j<2:
                p.text(start+w/2,y-27,1 if j==0 else i,c,size=16,bold=True)
            def voltage(u):
                t=(u-start)/w
                low,high=sin(turn*3*t),i*sin(turn*4*t)
                return y-18*(low,high,low+high)[j]
            p.plot(start,start+w,voltage,c,2.1,n=144)
    p.arrow(x,291,x+2*w,291,soft,1.2)
    p.text(x+w,311,'Time',soft)
    return 320,'During the first microsecond only the 3 MHz tone is on, sending one and zero. In the second both the 3 MHz and 4 MHz tones are on, sending one and one. The receiver measures their sum as one voltage.'


@drawing('Power measured at four connections')
def levels(p):
    xs = [14,135,239,374]
    for x,v,m in zip(xs,['0','20','16.99','26.99'],[1,100,50,500]):
        y = 150-3.6*float(v)
        anchor = 'start' if x==14 else 'end' if x==374 else 'middle'
        p.line(x,y,x,161,faint,1,'3 3')
        p.text(x,110 if x==14 else y-14,v+' dBm',ink,anchor)
        p.dot(x,y,4)
        p.text(x,185,str(m)+' mW',blue,anchor,bold=True)
    for i,(y1,y2,g) in enumerate([(150,78,'+20 dB'),(78,89,'−3.01 dB'),(89,53,'+10 dB')]):
        x1,x2=xs[i]+6,xs[i+1]-6
        p.arrow(x1,y1,x2,y2,rust,1.7)
        p.text((x1+x2)/2,max(y1,y2)+5 if i!=1 else 120,g,rust)
    return 195,'Power at four successive ports in a chain. One milliwatt becomes 100, then 50, then 500 milliwatts.'


@drawing('Sharing 200 mW among ten or forty blocks')
def shares(p):
    p.text(12,19,'Power per block',soft,'start')
    for j,(n,v,label) in enumerate([(10,20,'10 RBs'),(40,5,'40 RBs')]):
        x=24+j*180
        p.line(x,40,x,156)
        p.line(x,156,x+165,156)
        for k in range(n):
            p.box(x+4*k,156-5*v,4,5*v,blue if not j else rust,.24,.8)
        p.text(x+n*2,146-5*v,f'≈{v} mW',blue if not j else rust,'start' if not j else 'middle')
        p.text(x+80,179,label,ink,bold=True)
    return 189,'A tall allocation of ten 20 mW blocks and a wide allocation of forty 5 mW blocks have equal area.'


@drawing('A resource block on the time–frequency grid')
def grid(p):
    x,y=88,41
    for i in range(14):
        for k in range(12):
            c=rust if (i,k)==(9,4) else blue if i==2 or k==8 else faint
            p.box(x+20*i,y+14*k,19,13,c,.8 if c==rust else .18 if c==blue else .06,.7)
    p.span(88,368,29,'14 symbol intervals')
    p.text(77,113,'12 tones',ink,'end')
    p.text(77,136,'1 RB',ink,'end',bold=True)
    p.arrow(86,224,369,224,soft,1.4)
    p.text(226,243,'Time',soft)
    p.arrow(241,67,276,103,rust)
    p.text(211,64,'1 RE',rust,bold=True)
    return 250,'One resource block over fourteen symbol intervals. A column contains twelve simultaneous tones. One cell is one resource element.'


@drawing('Reading an antenna’s radiation pattern')
def pattern(p):
    for x,title,gain in [(98,'Uniform',lambda t:1),(294,'Directional',lambda t:1+cos(t))]:
        y=108
        p.text(x,20,title,ink,bold=True)
        for r in [28,56]:
            p.dot(x,y,r,faint,'none')
        p.line(x-72,y,x+91,y,soft,1,'4 4')
        p.line(x,y-65,x,y+65,soft,1,'4 4')
        pts=[]
        for j in range(145):
            a=j*turn/144
            r=38*gain(a)
            pts.append((x+r*cos(a),y-r*sin(a)))
        p.path(pts,blue,2.2)
        p.dot(x,y,3.2,ink)
        p.arrow(x,y,x+38*gain(0),y,rust,2.3)
        p.text(x,194,'1× forward' if x<200 else '2× forward',rust,bold=True)
    return 206,'Polar sections of two equal-power sources. Radius shows intensity. One is uniform and one has twice the intensity forward and zero backward.'


@drawing('How two waves add at a receiving antenna')
def addition(p):
    for col,(name,sign) in enumerate([('Same phase',1),('Half a cycle apart',-1)]):
        x=18+col*198
        p.text(x+82,20,name,ink,bold=True)
        for y,a,label,c in [(62,16,'A',blue),(119,16*sign,'B',rust),(199,16*(1+sign),'A + B',ink)]:
            p.line(x,y,x+164,y,faint,1)
            p.plot(x,x+164,lambda u:y-a*sin(turn*2*(u-x)/164),c,2.3)
            if col==0:
                p.text(200,y+4,label,soft,size=13)
        p.line(x,151,x+164,151,faint,1,'3 3')
        p.arrow(x,245,x+164,245,soft,1)
        p.text(x+82,263,'Time',soft)
    return 273,'At left two equal voltage traces line up and sum to twice their individual amplitudes. At right the second trace lags by half a cycle, so the sum is zero at every instant.'


@drawing('Slant range at two elevations')
def elevation(p):
    # A section through a spherical Earth, using consistent geometry.
    R=310
    h=R*550/6371
    x,y=65,450
    ang=pi/6
    d=sqrt((R+h)**2-(R*cos(ang))**2)-R*sin(ang)
    a,b=x+d*cos(ang),y-R-d*sin(ang)
    for k,c in [(R,ink),(R+h,soft)]:
        p.plot(9,298,lambda t:y-sqrt(k*k-(t-x)**2),c,1.5,'5 4' if k>R else None)
    p.line(x,140,379,140,soft,1,'3 3')
    p.line(x,140,x,140-h,blue,2)
    p.line(x,140,a,b,rust,2.5)
    for u,v,c in [(x,140,ink),(x,140-h,blue),(a,b,rust)]:
        p.dot(u,v,3,c)
    p.text(x,164,'Phone')
    p.text(73,43,'Overhead',blue)
    p.text(73,64,'550 km',blue,bold=True)
    p.line(x,73,x,107,blue,1)
    p.text(200,66,'30° elevation',rust)
    p.text(200,87,'993 km',rust,bold=True)
    p.line(158,93,a+3,b-3,rust)
    p.text(372,132,'Local horizontal',soft,'end')
    p.text(330,203,'Orbit',soft)
    p.text(212,214,'Surface',ink)
    p.line(225,199,234,191,ink)
    return 253,'At one altitude a satellite overhead is 550 km from the phone. At 30 degrees above the horizon it is 993 km away.'


@drawing('Why the first receiver stage matters')
def stages(p):
    for j,(l,r,total) in enumerate([('Filter','Amplifier','4.30 dB'),('Amplifier','Filter','1.61 dB')]):
        y=15+j*97
        for k,title in enumerate((l,r,'Later stage')):
            x=9+k*137
            c=rust if title=='Filter' else blue if title=='Amplifier' else soft
            p.box(x,y,107,49,c,.07)
            p.text(x+53,y+19,title,c,bold=True)
            p.text(x+53,y+39,{'Filter':'−3 dB','Amplifier':'+20 dB','Later stage':'0 dB'}[title],c)
            if k<2:p.arrow(x+110,y+24,x+133,y+24,soft,1.3,6)
        p.text(200,y+72,'Gain 17 dB     ·     Noise figure '+total)
    return 197,'A three-stage receiver with a 3 dB filter loss before or after a 20 dB amplifier. The gain stays fixed and the noise figure changes.'

@drawing('Two interference traces with the same average')
def bursts(p):
    for j in range(2):
        y=83+j*143
        p.text(12,y-(60 if j==0 else 83),['Even interference','One collision in ten slots'][j],bold=True,anchor='start')
        for i in range(10):
            x=14+i*37
            h=60 if j and i==6 else 0 if j else 6
            p.box(x,y-6,33,6,blue,.8)
            if h:p.box(x,y-6-h,33,h,rust,.7)
        p.line(10,y,387,y)
        p.line(10,y-12,387,y-12,ink,1,'4 4')
        p.text(14,y+20,['Every slot at 6.99 dB','9 slots at 10 dB, one at −0.41 dB'][j],anchor='start')
    return 256,'Two ten-slot records have the same average disturbance. One has continuous interference and the other a single burst in slot seven.'


@drawing('Power inside a measurement window')
def reference(p):
    p.text(18,22,'Power in one measurement window',ink,'start',bold=True)
    for k,(y,v) in enumerate([(40,68),(117,213)]):
        p.box(20,y,70,26,blue,.68)
        p.box(90,y,v,26,rust,.54)
        p.box(90+v,y,32,26,soft,.28)
        p.span(20,122+v,y+35,['Quiet cell','Busy cell'][k],ink,18)
    for x,l,c,a in [(18,'Reference',blue,.68),(147,'Other signals',rust,.54),(308,'Noise',soft,.28)]:
        p.box(x,197,14,14,c,a)
        p.text(x+22,209,l,c,'start')
    return 223,'Two schematic measurements show the same reference contribution and noise. Other signals enlarge the second total.'


@drawing('Two tones with identical samples')
def aliases(p):
    for j,(f,label) in enumerate([(.2,'200 kHz'),(1.2,'1,200 kHz')]):
        y=69+112*j
        p.text(15,y-46,label,blue if j==0 else rust,'start',bold=True)
        p.line(17,y,382,y,faint)
        for i in range(6):
            x=25+i*70
            p.line(x,y-37,x,y+37,faint,1,'3 4')
        p.plot(25,375,lambda x:y-32*cos(turn*f*(x-25)/70),blue if j==0 else rust,n=192)
        for i in range(6):p.dot(25+i*70,y-32*cos(turn*f*i),3.5,ink)
    for i in range(6):p.text(25+i*70,239,str(i))
    p.text(200,263,'Time (µs)',soft)
    return 271,'One cycle and six cycles over five microseconds produce identical sample values at every whole microsecond.'


@drawing('The two carrier waves in an I/Q pair')
def carrier(p):
    for x,y,c,l in [(23,55,blue,'I = 1, Q = 0'),(23,159,rust,'I = 0, Q = 1')]:
        p.line(x,y,377,y,faint)
        p.text(200,y-35,l,c,bold=True)
        for k in range(5):
            p.line(x+k*88,y-30,x+k*88,y+30,faint,1,'4 4')
        f=lambda t:y-27*(cos(t) if c==blue else -sin(t))
        p.plot(x,x+352,lambda t:f(turn*(t-x)/352),c)
        for k in range(5):p.dot(x+k*88,f(turn*k/4),3,c)
    for k,t in enumerate(['0','¼','½','¾','1']):p.text(23+k*88,217,t)
    p.text(200,241,'Carrier cycles',soft)
    return 250,'A cosine begins at its peak. The negative sine begins at zero and first reaches its negative peak a quarter cycle later.'


@drawing('A quarter turn in the I/Q plane')
def quadrature(p):
    x,y=200,139
    p.axes(x,y,116)
    p.dot(x,y,87.68,faint,'none')
    for sign,c,l in [(1,blue,'(1, 1)'),(-1,rust,'(−1, 1)')]:
        a=x+sign*62
        p.line(a,77,a,y,c,1,'4 3')
        p.arrow(x,y,a,77,c,2.5)
        p.text(a+sign*38,72,l,c,bold=True)
    p.line(138,77,262,77,soft,1,'3 4')
    p.path([(x+40*cos(t*pi/180),y-40*sin(t*pi/180)) for t in range(46,136)],soft,1.2)
    p.text(255,35,'90° turn',soft)
    p.text(284,200,'Same length',soft,'start')
    return 265,'Rotating the vector from (1,1) to (−1,1) changes the sign of I. Both vectors have length square root of two.'


@drawing('The moving average at a step')
def fir(p):
    x=40
    p.text(20,22,'Input stream',anchor='start',bold=True)
    p.cells(x,39,['0','0','1','1','1','1','1','1'],40,30,[soft]*2+[blue]*6)
    p.span(x,x+160,80,'First window',rust,18)
    p.span(x+40,x+200,113,'Next window',blue,18)
    p.text(20,162,'Output stream',anchor='start',bold=True)
    for i,v in enumerate([0,0,.25,.5,.75,1,1,1]):
        a=x+20+i*40
        p.line(a,232,a,232-53*v,blue,2)
        p.dot(a,232-53*v,3,rust if i==3 else blue)
    p.line(30,232,364,232,soft)
    p.text(16,184,'1')
    p.text(16,237,'0')
    p.text(180,249,'½',rust)
    p.text(220,249,'¾',blue)
    return 259,'A four-tap moving average advances by one sample. Windows with two and three ones yield one half and three quarters at their right edges.'


@drawing('A tone between Fourier bins')
def bins(p):
    for j,f in enumerate([5,5.5]):
        y=108+j*122
        p.text(12,y-85,f'{f} cycles in the record',ink,'start',bold=True)
        for k in range(11):
            val=abs(sum(complex(cos(turn*(f-k)*n/32),sin(turn*(f-k)*n/32)) for n in range(32)))/32
            x=36+k*33
            p.line(x,y,x,y-67*val,blue if k==5 else rust,2.4)
            p.dot(x,y-67*val,3,blue if k==5 else rust)
            if j:p.text(x,y+19,k)
        p.line(29,y,378,y,soft)
        p.text(15,y+4,'0',soft)
        p.text(15,y-61,'1',soft)
    p.text(201,269,'Bin index',soft)
    return 277,'Normalized amplitudes for a 32-sample rectangular transform. At five cycles only bin five is nonzero. At five and a half cycles bins five and six tie and other bins have energy too.'


@drawing('QPSK and QAM at the same mean energy')
def alphabets(p):
    for x,L,title in [(68,2,'QPSK'),(200,4,'16-QAM'),(332,8,'64-QAM')]:
        p.text(x,20,title,ink,bold=True)
        p.line(x-61,95,x+61,95,soft)
        p.line(x,34,x,156,soft)
        dx=41/sqrt(2*(L**2-1)/3)
        for i in range(L):
            for j in range(L):
                p.dot(x+dx*(2*i-L+1),95+dx*(2*j-L+1),2.7 if L!=8 else 2.1,blue)
        p.span(x-dx,x+dx,166,['1.414','0.632','0.309'][[2,4,8].index(L)],rust,20)
    p.text(200,220,'Nearest point spacing at unit mean energy',soft)
    return 232,'QPSK, 16-QAM and 64-QAM on the same I and Q scales. Increasing the number of points reduces separation at fixed average symbol energy.'


@drawing('Decision boundaries in 16-QAM')
def decisions(p):
    for k in range(4):
        for j in range(4):p.dot(56+k*49,46+j*49,3.4,blue)
    for k in range(3):
        for i in (0,1):
            v=80.5+49*k
            p.line(*( (v,22,v,218) if i else (32,v,228,v)),soft,1,'4 4')
    p.box(130,81,48,48,blue,.12,0)
    p.arrow(154,95,188,95,rust)
    p.dot(188,95,3.6,rust)
    p.line(188,101,245,151,rust,1)
    p.text(249,156,'Received',rust,'start')
    p.line(154,89,246,45,blue,1)
    p.text(249,50,'Sent (1, 1)',blue,'start')
    p.line(209,95,245,95,soft,1)
    p.text(249,100,'Chosen (3, 1)',ink,'start')
    for j,v in enumerate(['−3','−1','1','3']):
        p.text(56+49*j,239,v)
        p.text(17,198-49*j,v)
    p.text(255,239,'I',soft)
    p.text(17,19,'Q',soft)
    return 248,'The point at I equals 1, Q equals 1 crosses the vertical decision boundary at I equals 2. The nearest point is then (3,1).'


@drawing('Reading the odds from two likelihood curves')
def odds(p):
    for c,a,l in [(rust,-1,'Sent −1'),(blue,1,'Sent +1')]:
        x=200+62*a
        p.text(x,24,l,c,bold=True)
        p.plot(14,386,lambda u:159-114*exp(-((u-x)/62)**2),c,n=112)
        p.dot(231,159-114*exp(-(.5-a)**2),3.5,c)
    p.line(14,159,386,159,soft)
    p.line(200,37,200,159,soft,1,'4 3')
    p.line(231,39,231,159,ink,1.2,'4 3')
    for j in range(-2,3):p.text(200+62*j,181,j)
    p.text(233,208,'Observed amplitude +0.5',ink)
    p.arrow(232,192,232,166,soft,1.1,6)
    return 220,'Two Gaussian likelihood curves for equal variance of one half. At the observed amplitude of 0.5 the +1 curve is about 7.39 times higher.'


@drawing('Repeated and new coded positions')
def parity(p):
    p.text(16,24,'Code positions',anchor='start',bold=True)
    for i in range(10):p.text(113+28*i,51,i)
    for j,(title,indices) in enumerate([('First send',range(6)),('Retry',[4,5,6,7,8,9]),('Seen',[*range(10)])]):
        y=65+j*52
        p.text(90,y+21,title,anchor='end')
        for k in range(10):
            n=int(k<6)+int(k>=4)
            c=blue if j==0 else rust if j==1 else ink
            p.box(99+28*k,y,26,32,c if k in indices else faint,.16 if k in indices else .04)
            if j==2:p.text(112+28*k,y+21,n,rust if n==2 else ink,bold=True)
    p.span(211,265,211,'Two repeats',rust,20)
    return 242,'A ten-position code sent six positions at a time. The second window starts at four, repeating positions four and five and filling four new positions.'


@drawing('Capacity at fixed total power')
def capacity(p):
    x=lambda u:40+337*u/40
    y=lambda v:172-v*9
    for i in [0,5,10,15]:
        p.line(40,y(i),377,y(i),faint)
        p.text(30,y(i)+5,i,soft,'end')
    p.text(14,20,'Ideal rate (Mbit/s)',ink,'start',bold=True)
    limit = y(10*log10(exp(1))/log10(2))
    p.line(40,limit,377,limit,rust,1.6,'5 4')
    p.plot(x(.05),377,lambda u:y((u-40)*40/337*log10(1+10*337/((u-40)*40))/log10(2)),blue,2.4,n=180)
    for i in (1,5,10,20,40):
        v=i*log10(1+10/i)/log10(2)
        p.dot(x(i),y(v),3.1)
        p.text(x(i),191,i)
    p.text(196,217,'Bandwidth (MHz)',soft)
    p.text(317,27,'14.43 limit',rust)
    p.text(219,99,'11.70',blue)
    p.text(351,85,'12.88',blue)
    return 226,'The ideal rate at constant total signal power rises to 11.70 Mbit/s at 20 MHz and 12.88 at 40 MHz. Its asymptote is 14.43 Mbit/s.'

@drawing('The onset of amplifier compression')
def compression(p):
    x=lambda db:45+10*(db-5)
    y=lambda db:206-5*(db-5)
    p.text(16,20,'Actual output (dBm)',ink,'start',bold=True)
    for v in (5,15,25,35):
        p.text(32,y(v)+5,v,soft,'end')
        p.line(45,y(v),378,y(v),faint)
        p.text(x(v),225,v)
    p.line(45,y(30),378,y(30),rust,1.5,'5 4')
    p.text(102,73,'30 dBm limit',rust)
    p.line(45,206,375,y(38),soft,1.5,'4 4')
    p.plot(45,375,lambda q:y(5+(q-45)/10-10*log10(1+10**((q-45)/100-2.5))),blue,2.5)
    p.dot(x(30),y(26.99),3.5)
    p.line(x(30),y(26.99)+5,324,136,blue)
    p.text(312,154,'26.99 dBm',blue)
    p.text(200,252,'Output with ideal gain (dBm)',soft)
    return 264,'A power amplifier follows the ideal line at low power. With a 30 dBm ceiling, an ideal 30 dBm request produces only 26.99 dBm in this model.'


@drawing('Clipping a coordinate or the whole envelope')
def clip(p):
    for x,title,c in [(96,'Separate rails',rust),(300,'Radial limit',blue)]:
        y=132
        p.text(x,18,title,c,bold=True)
        p.axes(x,y,85)
        if c==blue:p.dot(x,y,53,c,'none')
        else:p.box(x-53,y-53,106,106,c,.055,1.6)
        p.line(x,y,x+79.5,y-39.75,ink,1.5,'3 3')
        p.dot(x+79.5,y-39.75,3.5,ink,paper)
        a,b=(53,39.75) if c==rust else (47.4,23.7)
        p.arrow(x,y,x+a,y-b,c,2.7)
        p.dot(x+a,y-b,3.2,c)
        p.text(x,243,'(1, 0.75)' if c==rust else '(0.894, 0.447)',c)
    return 255,'A point at (1.5,0.75) is clipped to (1,0.75) by separate rails and to approximately (0.894,0.447) by a unit radius limit.'


@drawing('Phase error as a chord')
def residual(p):
    x,y=62,208
    p.arrow(x,y,x,18,soft,1.2)
    p.arrow(x,y,360,y,soft,1.2)
    p.text(45,31,'Q',soft)
    p.text(367,227,'I',soft)
    p.arrow(x,y,242,y,blue,2.5)
    p.dot(242,y,3.5,blue)
    a=x+180*cos(pi/6)
    p.arrow(x,y,a,y-90,ink,1.7)
    p.dot(a,y-90,3,ink)
    p.arrow(242,205,a+1,123,rust,2.5)
    p.path([(x+180*cos(j*pi/180),y-180*sin(j*pi/180)) for j in range(61)],soft,1,'3 4')
    p.path([(x+56*cos(j*pi/180),y-56*sin(j*pi/180)) for j in range(31)],soft,1.2)
    p.text(142,194,'30°')
    p.text(249,106,'Measured',ink,'start')
    p.text(249,233,'Ideal',blue)
    p.text(248,159,'Error vector',rust,'start',bold=True)
    return 246,'A unit vector rotates through thirty degrees. The straight-line error vector is the chord between the two tips.'


@drawing('Power in adjacent channels')
def leakage(p):
    for k,(x,l) in enumerate([(26,'Lower'),(142,'Wanted'),(258,'Upper')]):
        c=blue if k==1 else rust
        p.text(x+58,22,l,c,bold=True)
        p.box(x,36,116,133,c,.065,1)
    p.text(200,60,'23 dBm',blue,bold=True)
    p.text(85,105,'−21 dBm',rust)
    p.text(316,105,'−20 dBm',rust)
    p.plot(27,373,lambda x:158-87/(1+exp((abs(x-200)-48)/3))-15*exp(-((abs(x-200)-82)/28)**2)+2.5*sin(.47*x),ink,1.6,n=240)
    p.arrow(26,185,376,185,soft,1.2)
    p.text(200,207,'Frequency',soft)
    return 218,'Schematic spectrum across three filter windows. The wanted channel carries 23 dBm, and the adjacent channels carry minus 21 and minus 20 dBm.'


@drawing('Overlapping tones and their zeros')
def orthogonal(p):
    p.text(18,19,'Response of each tone',ink,'start',bold=True)
    for i in range(6):
        x=35+66*i
        p.line(x,40,x,192,faint,1,'4 3')
        p.text(x,214,i)
    p.line(35,192,365,192,soft)
    for center,c,d in [(167,blue,None),(233,rust,'5 3')]:
        def wave(x):
            u=(x-center)/66
            return 192-140*(abs(sin(pi*u)/(32*sin(pi*u/32))) if abs(u)>1e-9 else 1)
        p.plot(35,365,wave,c,2.3,d,300)
        p.dot(center,52,3.2,c)
        p.dot(400-center,192,4,c,paper)
    p.text(126,50,'Bin 2',blue)
    p.text(274,50,'Bin 3',rust)
    p.text(200,242,'Frequency in bin spacings',soft)
    return 253,'Two overlapping frequency responses have peaks at bins two and three. The peak of each tone coincides with a zero of the other.'


@drawing('How a missing sample spoils cancellation')
def cancel(p):
    for x,full in [(96,True),(298,False)]:
        y=124
        p.text(x,22,'4 samples' if full else '3 samples',bold=True)
        for a,b in [(0,-1),(1,0),(-1,0),(0,1)]:
            c=soft if b==1 and not full else blue
            if c==soft:p.line(x,y,x+69*a,y+69*b,c,1.4,'4 4')
            else:p.arrow(x,y,x+69*a,y+69*b,c,2.2)
        p.dot(x,y,2,ink)
        if not full:
            p.arrow(x+14,y,x+14,y-69,rust,2)
            p.text(x+25,y-24,'Sum',rust,'start')
        p.text(x,225,'Sum = 0' if full else 'Sum = j',ink if full else rust,bold=True)
    return 239,'The four vectors 1, j, −1 and −j cancel. Omitting the last vector leaves the sum j.'


@drawing('Tracing an echo through the cyclic prefix')
def prefix(p):
    x,w=31,28
    p.text(10,20,'Transmitted samples',anchor='start',bold=True)
    p.cells(x,62,[6,7,0,1,2,3,4,5,6,7,'',''],w,29,[rust]*2+[blue]*6+[rust]*2+[soft]*2)
    p.path([(x+9*w,58),(x+9*w,41),(x+w,41),(x+w,54)],rust,1.4)
    p.arrow(x+w,49,x+w,59,rust,1.4,6)
    p.text(166,35,'Copy the tail',rust)
    p.text(10,119,'Echo delayed by two samples',anchor='start',bold=True)
    p.cells(x,135,['','',6,7,0,1,2,3,4,5,6,7],w,29,[soft]*2+[rust]*2+[blue]*6+[rust]*2)
    for k in (2,10):
        p.line(x+k*w,58,x+k*w,103,ink,1.2,'4 4')
        p.line(x+k*w,125,x+k*w,184,ink,1.2,'4 4')
    p.span(x+2*w,x+10*w,183,'Eight samples used by the FFT',ink,20)
    return 216,'The eight useful samples are preceded by copies of six and seven. In the same time window a two-sample echo contributes six, seven, zero through five.'


@drawing('Three ways to divide a millisecond')
def slots(p):
    p.span(25,375,29,'1 millisecond')
    for j in range(3):
        y=67+68*j
        p.text(25,y-9,['15 kHz','30 kHz','60 kHz'][j],anchor='start',bold=True)
        p.text(375,y-9,['1 slot','2 slots','4 slots'][j],soft,'end')
        w=350/2**j
        for k in range(2**j):
            x=25+w*k
            c=rust if k%2 else blue
            p.box(x,y,w,26,c,.13,1.6)
            for i in range(1,14):
                p.line(x+w*i/14,y,x+w*i/14,y+26,c,.65)
    return 243,'One millisecond holds one, two or four nominal slots at 15, 30 and 60 kHz respectively. Each normal-prefix slot has fourteen symbols.'


@drawing('Time samples before and after transform precoding')
def peaks(p):
    for j in range(2):
        y=111+j*121
        p.text(14,y-89,['Direct mapping','Transform precoding'][j],anchor='start',bold=True)
        p.line(31,y,372,y,soft)
        power=[]
        for n in range(16):
            z=sum((1 if k<12 else -1)*complex(cos(turn*n*k/16),sin(turn*n*k/16)) for k in range(16))
            power.append(abs(z)**2/16 if not j else 1)
        for i,v in enumerate(power):
            x=45+i*21
            p.line(x,y,x,y-14*v,blue,2)
            p.dot(x,y-14*v,2.8)
        p.line(32,y-14,374,y-14,rust,1.3,'5 4')
        p.text(371,y-57,'Peak / mean = '+str(round(max(power),2))+'×',rust,'end')
        p.text(18,y-9,'1',soft)
    p.text(200,261,'Sixteen consecutive time samples',soft)
    return 272,'Normalized powers from a twelve-positive, four-negative BPSK sequence. Direct mapping gives peaks above the mean. Full spreading restores constant sampled power.'


@drawing('Reinforcement and cancellation on two paths')
def reflection(p):
    p.line(62,25,338,25,soft,2)
    p.text(200,17,'Reflecting surface',soft)
    p.path([(40,128),(177,25),(360,128)],rust,2.2)
    p.line(40,128,360,128,blue,2.3)
    p.text(193,115,'Direct path',blue)
    p.text(295,61,'Echo',rust)
    for x,l in [(40,'Source'),(360,'Phone')]:
        p.dot(x,128,4,ink)
        p.text(x,152,l)
    for x,sign in [(37,1),(243,-1)]:
        p.arrow(x,184,x+77,184,blue)
        p.arrow(x+77,193,x+77+sign*62,193,rust)
        p.arrow(x,218,x+77+sign*62,218,ink,2.5,6)
        p.text(x+67,248,'In phase' if sign==1 else 'Opposite phase')
    return 262,'A reflected wave takes a longer path. Two amplitude arrows of lengths one and 0.8 can leave a resultant as large as 1.8 or as small as 0.2.'


@drawing('Opposite Doppler shifts')
def motion(p):
    for j,(x,t) in enumerate([(67,'0 ms'),(200,'0.5 ms'),(333,'1 ms')]):
        y=99
        p.text(x,23,t,bold=True)
        p.dot(x,y,48,faint,'none')
        a=pi*j/4
        for s,c in [(1,blue),(-1,rust)]:
            p.arrow(x,y+(2*s if j==0 else 0),x+48*cos(a),y-48*s*sin(a)+(2*s if j==0 else 0),c,2.1,7)
        p.dot(x,y,2,ink)
        if j<2:p.arrow(x-48,173,x-48+96*cos(a),173,ink,2.4)
        else:p.dot(x-48,173,2,ink)
        p.text(x,201,['P = 1','P = ½','P = 0'][j],ink)
    return 212,'Two paths rotate at opposite 250 Hz offsets. Their sum shrinks to zero in one millisecond as the arrows come into opposition.'


@drawing('A fade hidden between two pilots')
def pilots(p):
    p.text(10,19,'Channel amplitude',anchor='start',bold=True)
    p.line(30,180,379,180,soft)
    f=lambda x:60+103*exp(-((x-200)/51)**2)
    p.plot(30,370,f,blue,2.3)
    p.line(85,f(85),315,f(315),rust,1.8,'5 3')
    for x in (85,315):
        p.dot(x,f(x),4,rust)
        p.text(x,45,'Pilot',rust)
    p.dot(200,f(200),4,blue)
    p.line(200,65,200,155,soft,1,'3 3')
    p.line(205,115,260,130,soft,1)
    p.text(269,138,'Error',soft,'start')
    p.text(184,47,'Estimate',rust,'end')
    p.text(200,203,'Frequency',soft)
    return 218,'Known pilots sit on either side of a narrow fade. Straight interpolation misses a deep dip at a data position in between.'


@drawing('Independent and simultaneous outages')
def rescue(p):
    for j,m in enumerate([7,3]):
        y=45+j*110
        p.text(16,y-19,'Separate outages' if not j else 'Simultaneous outages',anchor='start',bold=True)
        for i,k in enumerate((3,m)):
            p.text(25,y+i*33+18,'AB'[i])
            p.cells(47,y+i*33,['×' if n==k else '' for n in range(10)],34,25,[rust if n==k else blue for n in range(10)])
    return 224,'Outages at receivers A and B occur once each in ten slots. In the upper example at least one succeeds in each slot. In the lower one they fail in the same slot.'


@drawing('Phase progression across a receive array')
def wavefront(p):
    p.line(28,202,373,202,soft,1)
    for i in range(4):
        x=62+i*88
        p.line(x,202,x,202-(x-62)/sqrt(3),soft,1,'3 3')
        p.dot(x,202,5,blue)
        p.text(x,225,str(i*90)+'°',blue,bold=True)
    p.line(43,213,353,34,rust,2)
    p.text(80,66,'Wavefront',rust)
    p.line(121,69,154,147,rust,1)
    p.line(223,20,223,105,soft,1,'3 3')
    p.arrow(223,29,258,89,blue)
    p.text(265,44,'30°',blue)
    p.span(62,150,238,'λ / 2',soft,18)
    return 268,'A sloping wavefront crosses a row of antennas. With half-wavelength spacing and arrival 30 degrees off broadside the phase increment is 90 degrees.'


@drawing('The separation of two channel columns')
def modes(p):
    for x,title,ang in [(52,'Distinct patterns',pi/2),(250,'Similar patterns',.19)]:
        y=172
        p.text(x+47,20,title,bold=True)
        p.line(x,y+11,x,40,soft,1)
        p.line(x-10,y,x+132,y,soft,1)
        p.path([(x+109*cos(t*pi/180),y-109*sin(t*pi/180)) for t in range(91)],faint,1,'4 4')
        p.arrow(x,y,x+109,y,blue,2.8)
        p.arrow(x,y,x+109*cos(ang),y-109*sin(ang),rust,2.8)
        p.line(x+109,y,x+109*cos(ang),y-109*sin(ang),soft,1.5,'3 3')
        p.text(x+51,204,'r = 0' if x==52 else 'r ≈ 0.98',soft)
    return 220,'Two unit channel columns at right angles are easy to distinguish. As their angle closes, information in their difference becomes weaker.'

@drawing('The power limit in a grant sweep')
def cap(p):
    xs=[73,167,261,355]
    y=lambda a:203-6*(a-5)
    p.text(18,21,'Power (dBm)',anchor='start',bold=True)
    for j in [7,10,13,17,20,23,26,29]:
        p.text(37,y(j)+5,j,soft,'end')
        p.line(47,y(j),377,y(j),faint,.8)
    for vals,c,d in [([20,23,26,29],soft,'5 4'),([20,23,23,23],blue,None),([13,13,10,7],rust,None)]:
        p.path([(x,y(v)) for x,v in zip(xs,vals)],c,2,d)
        for x,v in zip(xs,vals):p.dot(x,y(v),3,c)
    for x,v in zip(xs,[5,10,20,40]):p.text(x,220,v)
    p.text(233,49,'Request',soft)
    p.text(303,112,'Total sent',blue)
    p.text(189,191,'Per RB',rust)
    p.text(200,244,'Grant width (RBs)',soft)
    return 255,'For five, ten, twenty and forty resource blocks requested power rises by 3 dB per step. Actual total levels off at 23 dBm and per-block power then falls.'


@drawing('How two changes consume headroom')
def report(p):
    for i,(name,tgt,limit) in enumerate([('10 RBs',18,23),('20 RBs',21,23),('20 RBs',21,21)]):
        y=38+69*i
        p.text(12,y+6,name,anchor='start',bold=True)
        a,b=86+12*tgt,86+12*limit
        p.box(86,y-9,12*tgt,18,blue,.18)
        p.text(a-10,y+5,str(tgt)+' dBm',blue,'end')
        p.line(b,y-18,b,y+23,ink,2)
        if a!=b:p.box(a,y-9,b-a,18,rust,.47)
        p.text(369,y+39,str(limit-tgt)+' dB spare',rust,'end',bold=True)
    return 228,'A phone requests 18 dBm under a 23 dBm limit. Doubling the grant costs 3 dB. Reducing the limit by another 2 dB consumes the remaining headroom.'


@drawing('When a larger block stops paying off')
def crossover(p):
    X=lambda v:48+v*5.4
    Y=lambda b:195-.10*b
    p.text(13,21,'Expected bytes on the first try',anchor='start',bold=True)
    for b in (0,500,950,1500):
        p.line(48,Y(b),372,Y(b),faint)
        p.text(42,Y(b)+5,b,soft,'end')
    p.line(48,Y(950),372,Y(950),blue,2.5)
    p.line(48,Y(1500),372,Y(600),rust,2.4)
    a=X(100*(1-950/1500))
    p.dot(a,100,4,ink)
    p.line(a,106,a,195,ink,1,'4 3')
    p.text(a,87,'36.7%',bold=True)
    p.text(73,119,'1,000 B',blue,'start')
    p.text(140,51,'1,500 B',rust)
    for i in range(0,61,10):p.text(X(i),215,i)
    p.text(213,243,'First-attempt BLER of larger block (%)',soft)
    return 255,'Expected delivery for a 1,500-byte block falls through the 950 bytes expected from a 1,000-byte block at a 36.7 percent failure rate.'


@drawing('HARQ process reuse and idle slots')
def process(p):
    p.text(12,21,'Slot',soft,'start')
    for j in range(8):p.text(107+37*j,21,j)
    for k in range(3):
        y=40+k*41
        p.text(9,y+19,'Process '+str(k),anchor='start')
        for j in range(8):
            a=89+j*37
            if j<k:p.box(a,y,36,29,faint,.07)
            elif j%4==k:p.cells(a,y,[chr(65+3*(j//4)+k)],37,29,blue)
            else:p.box(a,y,36,29,soft,.1,.5)
        p.arrow(107+k*37,y+34,107+(k+4)*37,y+34,soft,1,6)
    p.text(10,193,'Launch',anchor='start',bold=True)
    p.cells(89,174,'ABC–DEF–',37,29,[blue]*3+[rust]+[blue]*3+[rust])
    p.text(200,233,'Three processes, four slots to reuse',soft)
    return 244,'Process zero launches A in slot zero and D in slot four. Slots three and seven have no process available even if every transmission succeeds.'


@drawing('Equal service totals, different waiting times')
def service(p):
    for j,(title,seq) in enumerate([('Alternating','AB'*6),('Batched','A'*6+'B'*6)]):
        y=41+91*j
        p.text(20,y-14,title,bold=True,anchor='start')
        p.cells(20,y,seq,30,30,[blue if c=='A' else rust for c in seq])
        p.text(20,y+52,'Longest wait for B in this trace',soft,'start')
        p.text(380,y+52,'1 slot' if not j else '6 slots',anchor='end')
    p.arrow(20,206,377,206,soft,1.2)
    p.text(197,226,'Time',soft)
    return 238,'Two twelve-slot schedules serve each phone six times. In the second schedule B waits through the first six slots.'


@drawing('Approach and departure at equal range')
def pass_track(p):
    p.text(200,18,'Direction of travel',soft)
    p.arrow(21,40,379,40,soft,1.3)
    for x,lab in [(50,'−60 s'),(200,'0 s'),(350,'+60 s')]:
        p.line(200,232,x,49,blue if x!=200 else rust,1.7)
        p.dot(x,49,4,blue if x!=200 else rust)
        p.text(x-15 if x<200 else x+21,72,lab,anchor='middle')
    p.line(50,50,50,232,faint,1,'4 4')
    p.line(350,50,350,232,faint,1,'4 4')
    p.text(75,162,'Closing',blue)
    p.text(315,162,'Receding',blue)
    p.text(210,112,'550 km',rust,'start')
    p.dot(200,232,4,ink)
    p.text(200,258,'Phone',bold=True)
    return 268,'Three positions of a satellite moving at 7.5 km/s on a level track. The ranges sixty seconds either side of closest approach are identical.'


@drawing('A timing marker and its return trip')
def timing(p):
    for x,l in [(77,'Station'),(323,'Phone')]:
        p.text(x,21,l,bold=True)
        p.arrow(x,36,x,234,soft,1.1)
    p.arrow(77,53,323,131,blue)
    p.arrow(323,131,77,209,rust)
    p.text(12,58,'0 ms',anchor='start')
    p.text(395,136,'3.34 ms',anchor='end')
    p.text(8,214,'6.67 ms',anchor='start')
    p.text(212,72,'Downlink',blue)
    p.text(210,202,'Uplink',rust)
    p.text(200,244,'Time runs downward',soft)
    return 256,'On symmetric thousand-kilometer paths the phone receives a marker after 3.34 milliseconds. An immediate reply reaches the station after 6.67 milliseconds in total.'


@drawing('A frequency correction growing stale')
def stale(p):
    p.text(15,21,'Frequency error (Hz)',anchor='start',bold=True)
    for j in (0,25,50,68):
        y=182-1.95*j
        p.line(45,y,372,y,rust if j==50 else faint,1,'4 3' if j==50 else None)
        p.text(37,y+4,j,rust if j==50 else soft,'end')
    for i in range(3):
        x=45+i*108
        p.path([(x,182),(x+108,49.4),(x+108,182)],blue,2.2)
        p.box(x+108*50/68,49,108*18/68,133,rust,.13,0)
    for j in range(4):p.text(45+j*108,202,100*j)
    p.text(210,230,'Time (ms)',soft)
    return 242,'Error grows at 680 Hz per second between 100 ms updates. In each interval it spends about 26 ms above 50 Hz before resetting.'


@drawing('Twice the noise at the same density')
def noise_band(p):
    p.text(16,21,'Noise per hertz',anchor='start',bold=True)
    p.box(44,62,154,117,blue,.14)
    p.box(198,62,154,117,rust,.14)
    for k,(x,c) in enumerate([(44,blue),(198,rust)]):
        p.text(x+77,113,['Original band','Added band'][k],c)
        p.text(x+77,139,'−104 dBm',c,bold=True)
    p.span(44,352,44,'',soft)
    p.line(23,179,377,179,soft)
    for x,i in [(44,0),(198,5),(352,10)]:p.text(x,200,i)
    p.text(200,227,'Bandwidth from lower edge (MHz)',soft)
    p.text(316,23,'−100.99 dBm total',ink)
    return 240,'Two adjacent 5 MHz rectangles of equal height each contain minus 104 dBm. Together they contain minus 100.99 dBm over 10 MHz.'


@drawing('Placing probes on either side of an attenuator')
def bench(p):
    for x,label,desc,c in [(14,'Transmitter','Drive',blue),(147,'Attenuator','Loss',rust),(280,'Receiver','Fixed gain',blue)]:
        p.box(x,96,106,57,c,.07)
        p.text(x+53,118,label,c,size=14,bold=True)
        p.text(x+53,139,desc)
    for i,x in enumerate([133,267]):
        p.arrow(x-13,124,x+13,124,ink,1.6,7)
        p.dot(x,124,2.4,ink)
        p.arrow(x,124,x,66,ink,1.2,6)
        p.text(x,50,'Probe '+('B' if i else 'A'),bold=True)
    p.text(200,21,'Measure the same burst at two points',soft)
    p.text(200,185,'Power flows from left to right',soft)
    return 196,'A transmitter feeds an attenuator and a fixed-gain receiver. Probe A is before the attenuator and probe B is after it.'


@drawing('Two ways to spend forty resource blocks')
def split(p):
    for k,(title,units) in enumerate([('One wide grant','26 units'),('Two smaller grants','32 units')]):
        y=42+92*k
        p.text(20,y-13,title,anchor='start',bold=True)
        p.text(380,y-13,units,anchor='end',bold=True)
        for j in range(40):
            c=blue if not k or j<10 else rust
            p.box(20+9*j,y,8,28,c,.45,1)
        if k:
            p.text(65,y+51,'A · 9.5',blue)
            p.text(240,y+51,'B · 22.5',rust)
        else:p.text(200,y+51,'A · 26',blue)
    p.text(200,218,'40 simultaneous resource blocks',soft)
    return 229,'One phone receives all forty blocks and delivers 26 units. Splitting ten and thirty blocks between two phones yields 9.5 plus 22.5 units.'


@drawing('Accounting for every byte in the queue')
def ledger(p):
    p.text(18,19,'Arrivals over 1,000 slots',anchor='start',bold=True)
    p.span(18,382,60,'450,000 bytes',ink)
    end=18+364*291300/450000
    p.box(18,74,end-18,49,blue,.18)
    p.box(end,74,382-end,49,rust,.18)
    p.text((18+end)/2,103,'291,300',blue,bold=True)
    p.text((382+end)/2,103,'158,700',rust,bold=True)
    p.text((18+end)/2,146,'Delivered',blue)
    p.text((382+end)/2,146,'Still queued',rust)
    p.text(200,182,'Discarded 0     ·     In flight 0',soft)
    return 194,'Seed 42 with twenty blocks and 450 arriving bytes per slot. The receiver delivers 291,300 bytes and 158,700 remain queued.'
