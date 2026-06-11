import { rvceTrees } from '../data/rvceTrees';

export function addTree(treeData) {
  const id = `t${Date.now()}`;
  const slug = treeData.commonName 
    ? treeData.commonName.toLowerCase().replace(/[^a-z0-9]+/g, '-') 
    : id;
  
  const newTree = {
    id,
    slug,
    ...treeData,
    dateAdded: new Date().toISOString()
  };
  
  rvceTrees.unshift(newTree);
  return newTree;
}

export function getAllTrees() {
  return rvceTrees;
}

export function getApprovedTrees() {
  return getAllTrees();
}

export function getTreeBySlug(slug) {
  return getAllTrees().find(t => t.slug === slug);
}

export function getTreeById(id) {
  return getAllTrees().find(t => t.id === id);
}

export function getTreeStats() {
  const trees = getAllTrees();
  
  const speciesSet = new Set(trees.map(t => t.scientificName));
  const categoryCounts = {};
  trees.forEach(t => {
    (t.medicinalBenefits || []).forEach(ben => {
      categoryCounts[ben] = (categoryCounts[ben] || 0) + 1;
    });
  });

  return {
    total: trees.length,
    approved: trees.length,
    pending: 0,
    species: speciesSet.size,
    families: 0,
    categoryCounts,
    recentTrees: trees.slice(0, 5)
  };
}

export function searchTrees(query, filters = {}) {
  let trees = getApprovedTrees();
  
  if (query) {
    const q = query.toLowerCase();
    trees = trees.filter(t => 
      t.commonName.toLowerCase().includes(q) ||
      t.scientificName.toLowerCase().includes(q)
    );
  }
  
  return trees;
}
