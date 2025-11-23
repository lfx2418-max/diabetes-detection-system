import { useState } from 'react';
import { uploadLabReport } from '../services/api';

const OcrUploader = ({ onDataExtracted }) => {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [preview, setPreview] = useState(null);

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile) {
      setFile(selectedFile);
      setError(null);
      
      // Create preview for images
      if (selectedFile.type.startsWith('image/')) {
        const reader = new FileReader();
        reader.onloadend = () => {
          setPreview(reader.result);
        };
        reader.readAsDataURL(selectedFile);
      } else {
        setPreview(null);
      }
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a file first');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const data = await uploadLabReport(file);
      onDataExtracted(data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to process the file. Please try again.');
      console.error('OCR Error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="ocr-uploader">
      <h2>Upload Lab Report</h2>
      <p className="subtitle">Upload a JPG, PNG, or PDF of your lab report for automatic data extraction</p>
      
      <div className="upload-container">
        <input
          type="file"
          accept="image/*,.pdf"
          onChange={handleFileChange}
          id="file-upload"
          className="file-input"
        />
        <label htmlFor="file-upload" className="file-label">
          <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>
            <polyline points="17 8 12 3 7 8"></polyline>
            <line x1="12" y1="3" x2="12" y2="15"></line>
          </svg>
          <span>{file ? file.name : 'Choose a file or drag it here'}</span>
        </label>

        {preview && (
          <div className="preview">
            <img src={preview} alt="Preview" />
          </div>
        )}

        {file && (
          <button
            onClick={handleUpload}
            disabled={loading}
            className="btn-primary"
          >
            {loading ? 'Processing...' : 'Extract Data'}
          </button>
        )}

        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

        {loading && (
          <div className="loading-spinner">
            <div className="spinner"></div>
            <p>Analyzing your lab report with AI...</p>
          </div>
        )}
      </div>
    </div>
  );
};

export default OcrUploader;

