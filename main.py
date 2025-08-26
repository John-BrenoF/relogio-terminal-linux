import curses, time, random
from datetime import datetime, timedelta

BLOCK = "█"
SPACE = " "
DIGITS = {
    "0":[" ███ ","█   █","█  ██","█ █ █","██  █","█   █"," ███ "],
    "1":["  █  "," ██  ","  █  ","  █  ","  █  ","  █  "," ███ "],
    "2":[" ███ ","█   █","    █","   █ ","  █  "," █   ","█████"],
    "3":[" ███ ","█   █","    █","  ██ ","    █","█   █"," ███ "],
    "4":["   █ ","  ██ "," █ █ ","█  █ ","█████","   █ ","   █ "],
    "5":["█████","█    ","█    ","████ ","    █","█   █"," ███ "],
    "6":[" ███ ","█   █","█    ","████ ","█   █","█   █"," ███ "],
    "7":["█████","    █","   █ ","  █  "," █   "," █   "," █   "],
    "8":[" ███ ","█   █","█   █"," ███ ","█   █","█   █"," ███ "],
    "9":[" ███ ","█   █","█   █"," ████","    █","█   █"," ███ "],
    ":":["     ","  ░  ","  ░  ","     ","  ░  ","  ░  ","     "],
    " ":["     "]*7
}
COLORS=["cyan","green","yellow","magenta","blue","red","white"]
COLOR_MAP={
    "black":curses.COLOR_BLACK,"red":curses.COLOR_RED,"green":curses.COLOR_GREEN,
    "yellow":curses.COLOR_YELLOW,"blue":curses.COLOR_BLUE,
    "magenta":curses.COLOR_MAGENTA,"cyan":curses.COLOR_CYAN,"white":curses.COLOR_WHITE
}
QUOTES=[
    "Keep it simple.","Focus on progress.","Done is better than perfect.",
    "Stay curious.","Time waits for no one."
]

def render_time_string(timestr,color_pair):
    rows=[""]*7
    for char in timestr:
        glyph=DIGITS.get(char,DIGITS[" "])
        for i in range(7): rows[i]+=glyph[i].replace("█",BLOCK).replace(" ",SPACE)+"  "
    return [(color_pair,line) for line in rows]

def parse_time_str(s):
    if s.endswith("m"): return int(s[:-1])*60
    if s.endswith("s"): return int(s[:-1])
    return int(s)

def main(stdscr):
    curses.curs_set(1); curses.start_color(); curses.use_default_colors()
    pair_map={}
    for idx,name in enumerate(COLOR_MAP.keys(),start=1):
        curses.init_pair(idx,COLOR_MAP[name],-1); pair_map[name]=curses.color_pair(idx)

    state={
        "mode":"clock","show_seconds":True,"h12":False,"color":"cyan","show_date":False,
        "stopwatch_start":None,"stopwatch_elapsed":0,"laps":[],
        "timer_end":None,"timer_duration":0
    }

    input_buffer=""; msg=""; blink=False

    while True:
        stdscr.erase(); h,w=stdscr.getmaxyx(); now=datetime.now()

        if state["mode"]=="clock":
            hour=now.hour; ampm=""
            if state["h12"]: ampm="AM" if hour<12 else "PM"; hour=hour%12 or 12
            timestr=f"{hour:02d}:{now.minute:02d}"
            if state["show_seconds"]: timestr+=f":{now.second:02d}"
            if state["h12"]: timestr+=" "+ampm
        elif state["mode"]=="stopwatch":
            elapsed=state["stopwatch_elapsed"]
            if state["stopwatch_start"]:
                elapsed+=(datetime.now()-state["stopwatch_start"]).total_seconds()
            m,s=divmod(int(elapsed),60); h2,m=divmod(m,60)
            timestr=f"{h2:02d}:{m:02d}:{s:02d}"
        elif state["mode"]=="timer":
            if state["timer_end"]:
                remaining=int((state["timer_end"]-datetime.now()).total_seconds())
                if remaining<=0: remaining=0; blink=not blink
                m,s=divmod(remaining,60); h2,m=divmod(m,60)
                timestr=f"{h2:02d}:{m:02d}:{s:02d}"
            else: timestr="00:00:00"

        lines=render_time_string(timestr,pair_map[state["color"]])
        top=max((h-(len(lines)+4))//2,0)
        for i,(c,line) in enumerate(lines):
            x=max((w-len(line))//2,0)
            attr=pair_map[state["color"]]
            if blink and state["mode"]=="timer": attr|=curses.A_REVERSE
            stdscr.addstr(top+i,x,line,attr)

        if state["show_date"]: stdscr.addstr(top+8,(w//2)-10,now.strftime("%A, %d %B %Y"))

        stdscr.addstr(h-4,1,"[c]color [s]secs [h]12h [d]date [w]stopwatch [t]timer [q]quit",curses.A_DIM)
        if msg: stdscr.addstr(h-3,1,msg[:w-2],curses.A_BOLD)
        stdscr.addstr(h-2,1,f"Mode:{state['mode']} | Color:{state['color']}")
        stdscr.addstr(h-1,1,"> "+input_buffer); stdscr.clrtoeol()
        stdscr.refresh()

        stdscr.nodelay(True)
        try: ch=stdscr.getch()
        except: ch=-1

        if ch==-1: time.sleep(0.1); continue
        if input_buffer.startswith("["):
            if ch in (curses.KEY_BACKSPACE,127,8): input_buffer=input_buffer[:-1]
            elif ch in (10,13):
                if input_buffer.endswith("]"):
                    cmd=input_buffer[1:-1].strip()
                    msg=handle_cmd(cmd,state)
                    if msg=="quit": break
                else: msg="Invalid command format (use [cmd])"
                input_buffer=""
            elif 32<=ch<127: input_buffer+=chr(ch)
        else:
            if ch==ord("q"): break
            elif ch==ord("s"): state["show_seconds"]=not state["show_seconds"]; msg="Toggled seconds"
            elif ch==ord("h"): state["h12"]=not state["h12"]; msg="Toggled 12h"
            elif ch==ord("c"):
                idx=(COLORS.index(state["color"])+1)%len(COLORS)
                state["color"]=COLORS[idx]; msg=f"Color {state['color']}"
            elif ch==ord("d"): state["show_date"]=not state["show_date"]
            elif ch==ord("w"): state["mode"]="stopwatch"; msg="Stopwatch mode"
            elif ch==ord("t"): state["mode"]="timer"; msg="Timer mode"
            elif ch in (curses.KEY_BACKSPACE,127,8): input_buffer=input_buffer[:-1]
            elif ch in (10,13):
                if input_buffer.startswith("[") and input_buffer.endswith("]"):
                    cmd=input_buffer[1:-1].strip()
                    msg=handle_cmd(cmd,state)
                    if msg=="quit": break
                input_buffer=""
            elif 32<=ch<127: input_buffer+=chr(ch)
#eu sei que eu coloquei muito if , mas ta funcionando... eu tentei dde ouutra maneira mas por algum motivo não funcionou (ദ്ദി˙ᗜ˙)
def handle_cmd(cmd,state):
    if not cmd: return ""
    parts=cmd.split()
    if parts[0] in ("quit","exit"): return "quit"
    if parts[0]=="date": state["show_date"]=not state["show_date"]; return "Toggled date"
    if parts[0]=="mode" and len(parts)>1:
        if parts[1] in ("clock","stopwatch","timer"): state["mode"]=parts[1]; return f"Mode {parts[1]}"
    if parts[0]=="start":
        if state["mode"]=="stopwatch": state["stopwatch_start"]=datetime.now()
        if state["mode"]=="timer" and state["timer_duration"]>0:
            state["timer_end"]=datetime.now()+timedelta(seconds=state["timer_duration"])
        return "Started"
    if parts[0]=="pause" and state["mode"]=="stopwatch" and state["stopwatch_start"]:
        state["stopwatch_elapsed"]+=(datetime.now()-state["stopwatch_start"]).total_seconds()
        state["stopwatch_start"]=None; return "Paused stopwatch"
    if parts[0]=="reset":
        if state["mode"]=="stopwatch": state.update(stopwatch_start=None,stopwatch_elapsed=0,laps=[]); return "Stopwatch reset"
        if state["mode"]=="timer": state.update(timer_end=None,timer_duration=0); return "Timer reset"
    if parts[0]=="lap" and state["mode"]=="stopwatch":
        elapsed=state["stopwatch_elapsed"]
        if state["stopwatch_start"]: elapsed+=(datetime.now()-state["stopwatch_start"]).total_seconds()
        state["laps"].append(elapsed); return f"Lap {len(state['laps'])} saved"
    if parts[0]=="laps": return "Laps: "+", ".join(f"{i+1}:{int(t)}s" for i,t in enumerate(state["laps"]))
    if parts[0]=="set" and len(parts)>2 and parts[1]=="timer":
        try: secs=parse_time_str(parts[2]); state["timer_duration"]=secs; return f"Timer set {secs}s"
        except: return "Invalid timer value"
    if parts[0]=="quote": return random.choice(QUOTES)
    if parts[0]=="help":
        return "Commands: date, mode [clock|stopwatch|timer], start, pause, reset, lap, laps, set timer 5m, quote, quit"
    return f"Unknown: {cmd}"

if __name__=="__main__": curses.wrapper(main)
