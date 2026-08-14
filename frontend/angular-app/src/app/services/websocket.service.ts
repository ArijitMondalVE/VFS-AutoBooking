import { Injectable } from '@angular/core';
import { Subject, Observable } from 'rxjs';

export interface WsMessage {
  event: string;
  data: any;
}

@Injectable({
  providedIn: 'root'
})
export class WebSocketService {
  private socket: WebSocket | null = null;
  private messageSubject = new Subject<WsMessage>();
  
  // Note: environment setup is out of scope of this exact task, assuming WS URL is derived from host
  private getWsUrl(): string {
    const loc = window.location;
    let wsUri = loc.protocol === 'https:' ? 'wss:' : 'ws:';
    wsUri += '//' + loc.host;
    wsUri += '/api/ws';
    // For local dev, hardcode to backend port 8000
    if (loc.hostname === 'localhost') {
      wsUri = 'ws://localhost:8000/api/ws';
    }
    return wsUri;
  }

  connect() {
    if (this.socket && (this.socket.readyState === WebSocket.OPEN || this.socket.readyState === WebSocket.CONNECTING)) {
      return;
    }

    this.socket = new WebSocket(this.getWsUrl());

    this.socket.onmessage = (event) => {
      if (event.data === 'pong') return;
      try {
        const msg: WsMessage = JSON.parse(event.data);
        this.messageSubject.next(msg);
      } catch (e) {
        console.error("Invalid WS message:", event.data);
      }
    };

    this.socket.onclose = () => {
      // Reconnect after 3 seconds
      setTimeout(() => this.connect(), 3000);
    };
    
    // Setup ping to keep alive
    setInterval(() => {
      if (this.socket?.readyState === WebSocket.OPEN) {
        this.socket.send('ping');
      }
    }, 30000);
  }

  getMessages(): Observable<WsMessage> {
    return this.messageSubject.asObservable();
  }
}
