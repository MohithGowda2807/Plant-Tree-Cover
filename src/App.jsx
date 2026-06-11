import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import Explore from './pages/Explore';
import Catalog from './pages/Catalog';
import Upload from './pages/Upload';
import TreeProfile from './pages/TreeProfile';
import './App.css';

export default function App() {
  return (
    <Router>
      <div className="app">
        <Navbar />
        <main className="main-content">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/explore" element={<Explore />} />
            <Route path="/catalog" element={<Catalog />} />
            <Route path="/upload" element={<Upload />} />
            <Route path="/tree/:slug" element={<TreeProfile />} />
          </Routes>
        </main>
        <footer className="footer">
          <div className="container">
            <p>🌱 TreeVault — Smart Tree Intelligence System</p>
            <p style={{ marginTop: '4px', fontSize: '0.75rem' }}>
              Transforming raw observations into structured scientific knowledge
            </p>
          </div>
        </footer>
      </div>
    </Router>
  );
}
