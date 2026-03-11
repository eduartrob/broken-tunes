import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';

// Interfaces basadas en tu README y código anterior
export interface Playlist {
  id: number;
  name: string;
  isDefault: boolean;
  icon?: string;
}

export interface Song {
  id: number;
  title: string;
  artist: string;
  isFavorite: boolean;
}

export interface Backup {
  id: number;
  title: string;
  backed_up_at: string;
}

@Component({
  selector: 'app-layout',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './layout.html',
  styleUrls: ['./layout.scss']
})
export class LayoutComponent {
  // 1. Listas según el README
  playlists: Playlist[] = [
    { id: 1, name: 'Todas las canciones', isDefault: true, icon: '🎵' },
    { id: 2, name: 'Favoritas', isDefault: true, icon: '⭐' },
    { id: 3, name: 'Rock 90s', isDefault: false, icon: '📋' },
    { id: 4, name: 'Para programar', isDefault: false, icon: '📋' }
  ];

  // 2. Canciones simuladas
  songs: Song[] = [
    { id: 1, title: 'Echoes of the Void', artist: 'Unknown Artist', isFavorite: true },
    { id: 2, title: 'Midnight Highway', artist: 'Neon Dreams', isFavorite: false },
    { id: 3, title: 'Synthesize Me', artist: 'The Grid', isFavorite: false }
  ];

  // 3. Backups simulados
  backups: Backup[] = [
    { id: 101, title: 'Echoes of the Void', backed_up_at: '2026-02-19 10:00' }
  ];

  activePlaylistId = 1;
  playbackSpeed = 1.0;

  // Funciones de UI
  selectPlaylist(id: number) {
    this.activePlaylistId = id;
  }

  toggleFavorite(song: Song) {
    song.isFavorite = !song.isFavorite;
  }

  deletePlaylist(list: Playlist) {
    if (list.isDefault) {
      alert('Error: No puedes borrar una lista por defecto.');
      return;
    }
    if (confirm(`¿Borrar la lista "${list.name}"?`)) {
      this.playlists = this.playlists.filter(p => p.id !== list.id);
    }
  }

  updateSpeed(event: Event) {
    const input = event.target as HTMLInputElement;
    this.playbackSpeed = parseFloat(input.value);
  }
}