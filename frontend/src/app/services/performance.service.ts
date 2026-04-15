import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, BehaviorSubject } from 'rxjs';
import { map, tap } from 'rxjs/operators';
import { environment } from '../../environments/environment';

export interface LatencyRecord {
  rtt: number;
  timestamp: number;
}

@Injectable({
  providedIn: 'root'
})
export class PerformanceService {
  private apiUrl = environment.apiUrl;
  
  // Guardamos la última métrica para mostrarla en el UI si es necesario
  private lastLatencySource = new BehaviorSubject<LatencyRecord | null>(null);
  lastLatency$ = this.lastLatencySource.asObservable();

  constructor(private http: HttpClient) {}

  /**
   * Mide el Round Trip Time (RTT) hacia el backend.
   * Parte fundamental del mantenimiento perfectivo propuesto.
   */
  measureLatency(): Observable<number> {
    const startTime = performance.now();
    
    return this.http.get(`${this.apiUrl}/ping`).pipe(
      map(() => {
        const endTime = performance.now();
        const rtt = Math.round(endTime - startTime);
        
        this.lastLatencySource.next({
          rtt,
          timestamp: Date.now()
        });
        
        return rtt;
      })
    );
  }
}
