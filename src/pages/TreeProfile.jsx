import { useParams, Link } from 'react-router-dom';
import { getTreeById } from '../services/treeStore';
import { formatCoords } from '../utils/helpers';
import './TreeProfile.css';

export default function TreeProfile() {
  const { slug: id } = useParams();
  const tree = getTreeById(id);

  if (!tree) {
    return (
      <div className="page container">
        <div className="empty-state">
          <div className="empty-state-icon">🌳</div>
          <h2>Tree Not Found</h2>
          <p>The tree you're looking for doesn't exist.</p>
          <Link to="/explore" className="btn btn-primary" style={{ marginTop: '1rem' }}>
            ← Back to Explore
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="page container">
      <div className="tree-profile">
        <Link to="/explore" className="tree-profile-back">← Back to Explore</Link>

        <div className="tree-profile-header">
          <div className="tree-profile-image-wrap">
            <img src={tree.image} alt={tree.commonName} className="tree-profile-image" />
          </div>

          <div className="tree-profile-info">
            <h1 className="tree-profile-name">{tree.commonName}</h1>
            <p className="tree-profile-scientific">{tree.scientificName}</p>

            <div className="tree-profile-categories">
              {tree.count && (
                <span className="tree-profile-tag" style={{ borderColor: 'var(--primary)', color: 'white', backgroundColor: 'var(--primary)' }}>
                  Count: {tree.count}
                </span>
              )}
              {(tree.medicinalBenefits || []).map(ben => (
                <span
                  key={ben}
                  className="tree-profile-tag"
                  style={{ borderColor: 'var(--primary)', color: 'var(--primary-dark)' }}
                >
                  {ben}
                </span>
              ))}
            </div>

            <div className="tree-profile-details">
              <div className="tree-profile-detail">
                <span className="tree-profile-detail-label">📍 Location</span>
                <span>RVCE Campus</span>
              </div>
              <div className="tree-profile-detail">
                <span className="tree-profile-detail-label">🌐 Coordinates</span>
                <span>{formatCoords(tree.lat, tree.lng)}</span>
              </div>
            </div>
          </div>
        </div>

        <div className="tree-profile-body" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '2rem' }}>
          <div className="tree-profile-col">
            <div className="glass-card">
              <h3 className="tree-profile-section-title">🌿 Medicinal Benefits & Uses</h3>
              <ul style={{ paddingLeft: '20px', marginTop: '10px' }}>
                {(tree.medicinalBenefits || []).map((benefit, index) => (
                  <li key={index} style={{ marginBottom: '8px', lineHeight: '1.5' }}>{benefit}</li>
                ))}
              </ul>
            </div>
          </div>
          
          {tree.taxonomy && (
            <div className="tree-profile-col">
              <div className="glass-card">
                <h3 className="tree-profile-section-title">🧬 Taxonomic Classification</h3>
                <div style={{ marginTop: '10px', display: 'flex', flexDirection: 'column', gap: '8px' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--border)', paddingBottom: '4px' }}>
                    <span style={{ fontWeight: '600', color: 'var(--text-secondary)' }}>Kingdom</span>
                    <span>{tree.taxonomy.kingdom}</span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--border)', paddingBottom: '4px' }}>
                    <span style={{ fontWeight: '600', color: 'var(--text-secondary)' }}>Phylum/Division</span>
                    <span>{tree.taxonomy.phylum}</span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--border)', paddingBottom: '4px' }}>
                    <span style={{ fontWeight: '600', color: 'var(--text-secondary)' }}>Class</span>
                    <span>{tree.taxonomy.class}</span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--border)', paddingBottom: '4px' }}>
                    <span style={{ fontWeight: '600', color: 'var(--text-secondary)' }}>Order</span>
                    <span>{tree.taxonomy.order}</span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--border)', paddingBottom: '4px' }}>
                    <span style={{ fontWeight: '600', color: 'var(--text-secondary)' }}>Family</span>
                    <span>{tree.taxonomy.family}</span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between', borderBottom: '1px solid var(--border)', paddingBottom: '4px' }}>
                    <span style={{ fontWeight: '600', color: 'var(--text-secondary)' }}>Genus</span>
                    <span>{tree.taxonomy.genus}</span>
                  </div>
                  <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                    <span style={{ fontWeight: '600', color: 'var(--text-secondary)' }}>Species</span>
                    <em>{tree.taxonomy.species}</em>
                  </div>
                </div>
              </div>
            </div>
          )}
        </div>

        {tree.specialInfo && (
          <div style={{ marginTop: '2rem' }}>
            <div className="glass-card" style={{ borderLeft: '4px solid var(--primary)', background: 'linear-gradient(135deg, rgba(30,58,138,0.05) 0%, rgba(30,58,138,0) 100%)' }}>
              <h3 className="tree-profile-section-title" style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                ✨ Botanical Insight
              </h3>
              <p style={{ marginTop: '12px', lineHeight: '1.6', color: 'var(--text-main)', fontSize: '1.05rem', fontStyle: 'italic' }}>
                "{tree.specialInfo}"
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
