(()=>{const bc=new BroadcastChannel('fakepeer');const peers={};let n=0;
function Em(){this.h={}};Em.prototype.on=function(e,f){(this.h[e]=this.h[e]||[]).push(f)};Em.prototype.emit=function(e,...a){(this.h[e]||[]).forEach(f=>f(...a))};
function Conn(peer,remote,cid){Em.call(this);this.peer=peer;this.remote=remote;this.cid=cid;this.open=false}
Conn.prototype=Object.create(Em.prototype);
Conn.prototype.send=function(d){bc.postMessage({k:'data',to:this.remote,from:this.peer.id,cid:this.cid,d:JSON.parse(JSON.stringify(d))})};
Conn.prototype.close=function(){this.open=false;bc.postMessage({k:'close',to:this.remote,cid:this.cid});this.emit('close')};
function Peer(id){Em.call(this);this.id=id||('anon'+Math.random().toString(36).slice(2));this.conns={};peers[this.id]=this;setTimeout(()=>this.emit('open',this.id),50)}
Peer.prototype=Object.create(Em.prototype);
Peer.prototype.connect=function(rid){const cid=this.id+'>'+rid+(n++);const c=new Conn(this,rid,cid);this.conns[cid]=c;bc.postMessage({k:'conn',to:rid,from:this.id,cid});return c};
Peer.prototype.destroy=function(){delete peers[this.id]};Peer.prototype.reconnect=function(){};
bc.onmessage=e=>{const m=e.data,p=peers[m.to];if(!p)return;
 if(m.k==='conn'){const c=new Conn(p,m.from,m.cid);p.conns[m.cid]=c;p.emit('connection',c);setTimeout(()=>{c.open=true;c.emit('open');bc.postMessage({k:'ack',to:m.from,cid:m.cid})},20)}
 else if(m.k==='ack'){const c=p.conns[m.cid];if(c){c.open=true;c.emit('open')}}
 else if(m.k==='data'){const c=p.conns[m.cid];if(c)c.emit('data',m.d)}
 else if(m.k==='close'){const c=p.conns[m.cid];if(c){c.open=false;c.emit('close')}}};
window.Peer=Peer;})();
