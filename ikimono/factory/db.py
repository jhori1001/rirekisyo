import sqlite3, time, json
from .common import ROOT
S="""CREATE TABLE IF NOT EXISTS projects(pid TEXT PRIMARY KEY,title TEXT,subject TEXT,status TEXT,created REAL,updated REAL);
CREATE TABLE IF NOT EXISTS stages(pid TEXT,stage TEXT,state TEXT,secs REAL,error TEXT,at REAL,PRIMARY KEY(pid,stage));
CREATE TABLE IF NOT EXISTS log(id INTEGER PRIMARY KEY,pid TEXT,stage TEXT,level TEXT,msg TEXT,at REAL);
CREATE TABLE IF NOT EXISTS uploads(id INTEGER PRIMARY KEY,pid TEXT,platform TEXT,url TEXT,at REAL);"""
def con():
    c=sqlite3.connect(ROOT/"factory.db",timeout=20); c.row_factory=sqlite3.Row; c.executescript(S); return c
def q(s,*a):
    c=con()
    try:
        with c: return [dict(r) for r in c.execute(s,a)]
    finally: c.close()
def status(pid,s): q("UPDATE projects SET status=?,updated=? WHERE pid=?",s,time.time(),pid)
def stage(pid,st,state,secs=0,err=None): q("INSERT OR REPLACE INTO stages VALUES(?,?,?,?,?,?)",pid,st,state,secs,err,time.time())
def log(pid,st,lv,m): q("INSERT INTO log(pid,stage,level,msg,at) VALUES(?,?,?,?,?)",pid,st,lv,m,time.time())
