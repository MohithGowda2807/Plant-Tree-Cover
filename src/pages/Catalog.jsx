import { useState, useEffect } from 'react';
import { getApprovedTrees } from '../services/treeStore';
import TreeCard from '../components/TreeCard';
import './Catalog.css';

export default function Catalog() {
  const [trees, setTrees] = useState([]);
  const [visibleCount, setVisibleCount] = useState(12);

  useEffect(() => {
    const allTrees = getApprovedTrees();
    setTrees(allTrees);
  }, []);

  const handleLoadMore = () => {
    setVisibleCount(prev => prev + 12);
  };

  return (
    <div className="page container">
      <div className="catalog-header">
        <h1 className="catalog-title">Tree Catalog</h1>
        <p className="catalog-subtitle">
          Browse all {trees.length} securely classified flora instances on the campus.
        </p>
      </div>

      <div className="grid grid-3 catalog-grid">
        {trees.slice(0, visibleCount).map(tree => (
          <TreeCard key={tree.id} tree={tree} />
        ))}
      </div>

      {visibleCount < trees.length && (
        <div className="catalog-load-more">
          <button className="btn btn-secondary btn-lg" onClick={handleLoadMore}>
            Show More
          </button>
        </div>
      )}
    </div>
  );
}
