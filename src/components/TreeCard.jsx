import { Link } from 'react-router-dom';
import ConfidenceBadge from './ConfidenceBadge';
import { getCategoryColor, truncateText } from '../utils/helpers';
import './TreeCard.css';

export default function TreeCard({ tree, compact = false }) {
  return (
    <Link to={`/tree/${tree.id}`} className={`tree-card glass-card ${compact ? 'compact' : ''}`}>
      <div className="tree-card-image-wrap">
        <img 
          src={tree.image} 
          alt={tree.commonName} 
          className="tree-card-image"
          loading="lazy"
          onError={(e) => { e.target.src = 'data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect fill="%231e293b" width="200" height="200"/><text x="100" y="100" text-anchor="middle" fill="%2364748b" font-size="60">🌳</text></svg>'; }}
        />
      </div>
      <div className="tree-card-body">
        <h3 className="tree-card-name">{tree.commonName}</h3>
        <p className="tree-card-scientific">{tree.scientificName}</p>
        {!compact && (
          <>
            <div className="tree-card-categories">
              {(tree.medicinalBenefits || []).slice(0, 2).map(ben => (
                <span 
                  key={ben} 
                  className="tree-card-tag"
                  style={{ borderColor: 'var(--primary)', color: 'var(--primary-dark)' }}
                >
                  {ben}
                </span>
              ))}
            </div>
            <div className="tree-card-meta">
              <span className="tree-card-location">📍 {tree.lat?.toFixed(4) ?? 'Unknown'}, {tree.lng?.toFixed(4) ?? 'Unknown'}</span>
            </div>
          </>
        )}
      </div>
    </Link>
  );
}
