import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { getTreeStats } from '../services/treeStore';
import './Hero.css';

export default function Hero() {
  const [stats, setStats] = useState({ total: 0, species: 0, families: 0 });

  useEffect(() => {
    const s = getTreeStats();
    setStats(s);
  }, []);

  return (
    <section className="hero">
      <div className="hero-particles">
        {Array.from({ length: 20 }).map((_, i) => (
          <span key={i} className="hero-particle" style={{
            left: `${Math.random() * 100}%`,
            top: `${Math.random() * 100}%`,
            animationDelay: `${Math.random() * 5}s`,
            animationDuration: `${3 + Math.random() * 4}s`,
            fontSize: `${12 + Math.random() * 16}px`,
            opacity: 0.15 + Math.random() * 0.2
          }}>
            {['🌿', '🍃', '🌱', '🍂', '🌳', '🌲'][Math.floor(Math.random() * 6)]}
          </span>
        ))}
      </div>

      <div className="hero-content animate-fade-in-up">
        <div className="hero-badge">
          <span className="hero-badge-dot"></span>
          Ecological Database
        </div>
        
        <h1 className="hero-title">
          RVCE Campus <span className="hero-gradient">Tree Map</span>
          <br />Biodiversity Catalog
        </h1>
        
        <p className="hero-subtitle">
          Explore the rich tree diversity across the RVCE campus. 
          Discover detailed profiles, medicinal benefits, and precise locations 
          of our campus flora.
        </p>

        <div className="hero-actions">
          <Link to="/explore" className="btn btn-primary btn-lg">
            🗺️ Explore Map
          </Link>
        </div>

        <div className="hero-stats">
          <div className="hero-stat">
            <span className="hero-stat-value">{stats.total}</span>
            <span className="hero-stat-label">Trees Cataloged</span>
          </div>
          <div className="hero-stat-divider"></div>
          <div className="hero-stat">
            <span className="hero-stat-value">{stats.species}</span>
            <span className="hero-stat-label">Species Identified</span>
          </div>
        </div>
      </div>

      <div className="hero-glow"></div>
    </section>
  );
}
