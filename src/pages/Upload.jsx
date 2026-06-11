import { useState, useRef } from 'react';
import { addTree } from '../services/treeStore';
import './Upload.css';

export default function Upload() {
  const [activeTab, setActiveTab] = useState('manual');
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isSuccess, setIsSuccess] = useState(false);
  
  // Image Upload State
  const [selectedImage, setSelectedImage] = useState(null);
  const [imagePreview, setImagePreview] = useState(null);
  const imageInputRef = useRef(null);

  // JSON File State
  const jsonFileInputRef = useRef(null);

  // JSON State
  const [jsonInput, setJsonInput] = useState('');
  const [jsonError, setJsonError] = useState('');

  // Form State
  const [formData, setFormData] = useState({
    commonName: '',
    scientificName: '',
    lat: '',
    lng: '',
    kingdom: 'Plantae',
    phylum: 'Tracheophyta',
    class: '',
    order: '',
    family: '',
    genus: '',
    species: '',
    benefits: ''
  });

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleJsonChange = (e) => {
    setJsonInput(e.target.value);
    setJsonError('');
    try {
      if (e.target.value.trim()) {
        JSON.parse(e.target.value);
      }
    } catch (err) {
      setJsonError('Invalid JSON format: ' + err.message);
    }
  };

  const handleImageClick = () => {
    imageInputRef.current.click();
  };

  const handleImageChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      setSelectedImage(file);
      setImagePreview(URL.createObjectURL(file));
    }
  };

  const handleJsonFileClick = () => {
    jsonFileInputRef.current.click();
  };

  const handleJsonFileChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (event) => {
        const fileContent = event.target.result;
        setJsonInput(fileContent);
        try {
          JSON.parse(fileContent);
          setJsonError('');
        } catch (err) {
          setJsonError('Invalid JSON format in file: ' + err.message);
        }
      };
      reader.readAsText(file);
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (activeTab === 'json' && jsonError) return;

    setIsSubmitting(true);
    
    // Process Submission
    setTimeout(() => {
      try {
        if (activeTab === 'manual') {
          const newTree = {
            ...formData,
            lat: parseFloat(formData.lat) || null,
            lng: parseFloat(formData.lng) || null,
            medicinalBenefits: formData.benefits ? formData.benefits.split(',').map(b => b.trim()) : [],
            thumbnail: imagePreview || null // Using the blob URL for instant preview
          };
          delete newTree.benefits; // remove temporary field
          addTree(newTree);
        } else if (activeTab === 'json') {
          const parsedTrees = JSON.parse(jsonInput);
          const treeArray = Array.isArray(parsedTrees) ? parsedTrees : [parsedTrees];
          treeArray.forEach(tree => {
            addTree(tree);
          });
        }
        
        setIsSubmitting(false);
        setIsSuccess(true);
        
        // Reset after 3 seconds
        setTimeout(() => {
          setIsSuccess(false);
          setFormData({
            commonName: '', scientificName: '', lat: '', lng: '',
            kingdom: 'Plantae', phylum: 'Tracheophyta', class: '',
            order: '', family: '', genus: '', species: '', benefits: ''
          });
          setJsonInput('');
          setSelectedImage(null);
          setImagePreview(null);
        }, 3000);
      } catch (err) {
        setIsSubmitting(false);
        alert("Error saving to database: " + err.message);
      }
    }, 800);
  };

  return (
    <div className="upload-page container">
      <div className="upload-header">
        <h1 className="upload-title">Catalog New Flora</h1>
        <p className="upload-subtitle">
          Contribute to the TreeVault database by manually entering botanical details or uploading structured JSON data.
        </p>
      </div>

      <div className="upload-container glass-card">
        {isSuccess ? (
          <div className="upload-success animate-fade-in-up">
            <div className="success-icon">✅</div>
            <h2>Successfully Uploaded!</h2>
            <p>Your submission has been saved to the database.</p>
            <p className="text-secondary" style={{marginTop: '1rem'}}>Go to the Home page to see it in "Recently Cataloged"!</p>
          </div>
        ) : (
          <>
            <div className="upload-tabs">
              <button 
                className={`tab-btn ${activeTab === 'manual' ? 'active' : ''}`}
                onClick={() => setActiveTab('manual')}
              >
                📝 Manual Entry
              </button>
              <button 
                className={`tab-btn ${activeTab === 'json' ? 'active' : ''}`}
                onClick={() => setActiveTab('json')}
              >
                {`{ }`} JSON Bulk Upload
              </button>
            </div>

            <form onSubmit={handleSubmit}>
              {activeTab === 'manual' ? (
                <div className="animate-fade-in-up">
                  <div className="upload-dropzone" onClick={handleImageClick}>
                    <input 
                      type="file" 
                      accept="image/*" 
                      ref={imageInputRef} 
                      onChange={handleImageChange} 
                      style={{display: 'none'}} 
                    />
                    {imagePreview ? (
                      <div style={{ position: 'relative' }}>
                        <img src={imagePreview} alt="Preview" style={{maxHeight: '200px', borderRadius: '8px', objectFit: 'cover'}} />
                        <p className="text-secondary" style={{marginTop: '0.5rem'}}>Click to change image</p>
                      </div>
                    ) : (
                      <>
                        <div className="dropzone-icon">📸</div>
                        <h3>Upload Image</h3>
                        <p className="text-secondary">Click to browse local files</p>
                      </>
                    )}
                  </div>

                  <div className="form-row">
                    <div className="form-group">
                      <label className="form-label">Common Name</label>
                      <input 
                        required
                        type="text" 
                        name="commonName"
                        className="form-input" 
                        placeholder="e.g. Banyan Tree"
                        value={formData.commonName}
                        onChange={handleInputChange}
                      />
                    </div>
                    <div className="form-group">
                      <label className="form-label">Scientific Name</label>
                      <input 
                        required
                        type="text" 
                        name="scientificName"
                        className="form-input" 
                        placeholder="e.g. Ficus benghalensis"
                        value={formData.scientificName}
                        onChange={handleInputChange}
                      />
                    </div>
                  </div>

                  <div className="form-row">
                    <div className="form-group">
                      <label className="form-label">Latitude</label>
                      <input 
                        type="number" 
                        step="any"
                        name="lat"
                        className="form-input" 
                        placeholder="12.9234"
                        value={formData.lat}
                        onChange={handleInputChange}
                      />
                    </div>
                    <div className="form-group">
                      <label className="form-label">Longitude</label>
                      <input 
                        type="number" 
                        step="any"
                        name="lng"
                        className="form-input" 
                        placeholder="77.5001"
                        value={formData.lng}
                        onChange={handleInputChange}
                      />
                    </div>
                  </div>

                  <h3 style={{ marginTop: '2rem', marginBottom: '1rem', color: 'var(--primary)' }}>Taxonomy Classification</h3>
                  <div className="form-row">
                    <div className="form-group">
                      <label className="form-label">Kingdom</label>
                      <input type="text" name="kingdom" className="form-input" value={formData.kingdom} onChange={handleInputChange} />
                    </div>
                    <div className="form-group">
                      <label className="form-label">Phylum</label>
                      <input type="text" name="phylum" className="form-input" value={formData.phylum} onChange={handleInputChange} />
                    </div>
                  </div>
                  <div className="form-row">
                    <div className="form-group">
                      <label className="form-label">Class</label>
                      <input type="text" name="class" className="form-input" placeholder="e.g. Magnoliopsida" value={formData.class} onChange={handleInputChange} />
                    </div>
                    <div className="form-group">
                      <label className="form-label">Order</label>
                      <input type="text" name="order" className="form-input" placeholder="e.g. Rosales" value={formData.order} onChange={handleInputChange} />
                    </div>
                  </div>
                  <div className="form-row">
                    <div className="form-group">
                      <label className="form-label">Family</label>
                      <input type="text" name="family" className="form-input" placeholder="e.g. Moraceae" value={formData.family} onChange={handleInputChange} />
                    </div>
                    <div className="form-group">
                      <label className="form-label">Genus</label>
                      <input type="text" name="genus" className="form-input" placeholder="e.g. Ficus" value={formData.genus} onChange={handleInputChange} />
                    </div>
                  </div>

                  <div className="form-group" style={{ marginTop: '1.5rem' }}>
                    <label className="form-label">Medicinal & Ethnobotanical Benefits</label>
                    <textarea 
                      name="benefits"
                      className="form-textarea" 
                      placeholder="Enter a comma separated list of properties..."
                      value={formData.benefits}
                      onChange={handleInputChange}
                    ></textarea>
                  </div>
                </div>
              ) : (
                <div className="animate-fade-in-up">
                  <div className="json-instructions">
                    <strong>Expected Format:</strong>
                    <br/>
                    {`[
  {
    "plant": "Mango Tree",
    "scientificName": "Mangifera indica",
    "latitude": 12.924,
    "longitude": 77.498,
    "count": 1
  }
]`}
                  </div>

                  <div className="form-group">
                    <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem', alignItems: 'center' }}>
                      <label className="form-label" style={{ marginBottom: 0 }}>Paste JSON Array or Upload File</label>
                      
                      <input 
                        type="file" 
                        accept=".json" 
                        ref={jsonFileInputRef} 
                        onChange={handleJsonFileChange} 
                        style={{display: 'none'}} 
                      />
                      <button 
                        type="button" 
                        onClick={handleJsonFileClick}
                        className="btn"
                        style={{ padding: '0.25rem 0.75rem', fontSize: '0.85rem', background: 'rgba(255,255,255,0.1)', color: 'white', border: '1px solid var(--glass-border)', borderRadius: '4px', cursor: 'pointer' }}
                      >
                        📂 Select .json File
                      </button>
                    </div>

                    <textarea 
                      required
                      className={`form-textarea json-textarea ${jsonError ? 'error' : ''}`}
                      placeholder="Paste your JSON data here..."
                      value={jsonInput}
                      onChange={handleJsonChange}
                    ></textarea>
                    {jsonError && <div className="json-error">⚠️ {jsonError}</div>}
                  </div>
                </div>
              )}

              <div className="form-actions">
                <button 
                  type="submit" 
                  className="btn btn-primary btn-lg" 
                  disabled={isSubmitting || (activeTab === 'json' && !!jsonError)}
                >
                  {isSubmitting ? 'Saving to Database...' : 'Save to Database'}
                </button>
              </div>
            </form>
          </>
        )}
      </div>
    </div>
  );
}
