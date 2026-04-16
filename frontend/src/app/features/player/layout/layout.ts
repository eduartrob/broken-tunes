// layout.ts — Componente principal del player conectado al backend
import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule, Router } from '@angular/router';
import { ApiService, Song, Playlist } from '../../../services/api.service';
import { PerformanceService } from '../../../services/performance.service';
import { Subscription, interval } from 'rxjs';

@Component({
  selector: 'app-layout',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './layout.html',
  styleUrls: ['./layout.scss']
})
export class LayoutComponent implements OnInit {
  playlists: Playlist[] = [];
  songs: Song[] = [];
  activePlaylistId: number | null = null;
  playbackSpeed = 1.0;
  currentSongUrl = '';
  currentSongTitle = '';
  currentSongArtist = '';
  newListName = '';
  showNewListForm = false;
  loading = false;
  errorMsg = '';
  
  // Métricas de latencia
  latency: number | null = null;
  private latencySub?: Subscription;

  constructor(
    private api: ApiService, 
    private router: Router,
    private performance: PerformanceService
  ) {}

  ngOnInit() {
    const token = localStorage.getItem('token');
    if (!token) {
      this.router.navigate(['/login']);
      return;
    }
    this.loadLists();
    this.loadSongs();
    this.initLatencyMonitoring();
  }

  ngOnDestroy() {
    this.latencySub?.unsubscribe();
  }

  // --- MONITOREO DE RENDIMIENTO ---
  initLatencyMonitoring() {
    // Medir inmediatamente
    this.performance.measureLatency().subscribe();

    // Medir cada 30 segundos
    this.latencySub = interval(30000).subscribe(() => {
      this.performance.measureLatency().subscribe({
        next: (rtt) => console.log(`Latency recorded: ${rtt}ms`),
        error: () => console.warn('Could not reach ping endpoint')
      });
    });

    // Suscribirse a los cambios para la UI
    this.performance.lastLatency$.subscribe(record => {
      if (record) this.latency = record.rtt;
    });
  }

  // --- CARGA DE DATOS ---
  loadLists() {
    this.api.getLists().subscribe({
      next: (lists) => {
        this.playlists = lists.map(l => ({
          ...l,
          icon: l.isDefault ? (l.name === 'Favoritas' ? '⭐' : '🎵') : '📋'
        }));
        if (this.playlists.length > 0) {
          this.activePlaylistId = this.playlists[0].id;
        }
      },
      error: () => { this.errorMsg = 'No se pudieron cargar las listas.'; }
    });
  }

  loadSongs() {
    this.api.getSongs().subscribe({
      next: (songs) => { this.songs = songs; },
      error: () => { this.errorMsg = 'No se pudieron cargar las canciones.'; }
    });
  }


  // --- ACCIONES DE LISTAS ---
  selectPlaylist(id: number) {
    this.activePlaylistId = id;
  }

  createList() {
    if (!this.newListName.trim()) return;
    this.api.createList(this.newListName.trim()).subscribe({
      next: (list) => {
        this.playlists.push({ ...list, icon: '📋' });
        this.newListName = '';
        this.showNewListForm = false;
      },
      error: () => { this.errorMsg = 'No se pudo crear la lista.'; }
    });
  }

  deletePlaylist(list: Playlist) {
    if (list.isDefault) {
      alert('No puedes borrar una lista por defecto.');
      return;
    }
    if (confirm(`¿Borrar la lista "${list.name}"?`)) {
      this.api.deleteList(list.id).subscribe({
        next: () => {
          this.playlists = this.playlists.filter(p => p.id !== list.id);
          if (this.activePlaylistId === list.id) {
            this.activePlaylistId = this.playlists[0]?.id ?? null;
          }
        },
        error: (err) => { this.errorMsg = err.error?.error || 'No se pudo borrar la lista.'; }
      });
    }
  }

  // --- REPRODUCCIÓN ---
  playSong(song: Song) {
    this.currentSongUrl = this.api.getPlayUrl(song.id);
    this.currentSongTitle = song.title;
    this.currentSongArtist = song.artist;
  }

  updateSpeed(event: Event) {
    const input = event.target as HTMLInputElement;
    this.playbackSpeed = parseFloat(input.value);
  }

  // --- FAVORITOS ---
  toggleFavorite(song: Song) {
    song.isFavorite = !song.isFavorite;
  }

  // --- SESIÓN ---
  logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    this.router.navigate(['/login']);
  }

  get currentUser(): string {
    const raw = localStorage.getItem('user');
    try { return JSON.parse(raw || '{}').name || 'Usuario'; }
    catch { return 'Usuario'; }
  }
}