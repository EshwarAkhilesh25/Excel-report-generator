/**
 * Excel Generator page component.
 */
import { useState } from 'react';
import { generateExcel, downloadExcel } from '../services/api';
import './ExcelGenerator.css';

function ExcelGenerator() {
  const [topic, setTopic] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [fileId, setFileId] = useState(null);
  const [downloadUrl, setDownloadUrl] = useState(null);

  const handleGenerate = async (e) => {
    e.preventDefault();
    
    if (!topic.trim()) {
      setError('Please enter a topic');
      return;
    }

    setLoading(true);
    setError(null);
    setFileId(null);
    setDownloadUrl(null);

    try {
      const response = await generateExcel(topic);
      setFileId(response.file_id);
      setDownloadUrl(response.download_url);
    } catch (err) {
      setError(err.error || 'Failed to generate Excel file. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleDownload = async () => {
    if (!fileId) return;

    try {
      const response = await downloadExcel(fileId);
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `generated_excel_${fileId}.xlsx`);
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
    } catch (err) {
      setError(err.error || 'Failed to download Excel file. Please try again.');
    }
  };

  const handleReset = () => {
    setTopic('');
    setFileId(null);
    setDownloadUrl(null);
    setError(null);
  };

  return (
    <div className="excel-generator">
      <div className="container">
        <header className="header">
          <h1>Data-Driven Excel Generator</h1>
          <p>Generate structured Excel files from curated datasets</p>
        </header>

        <form className="form" onSubmit={handleGenerate}>
          <div className="form-group">
            <label htmlFor="topic">Topic</label>
            <input
              type="text"
              id="topic"
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              placeholder="e.g., Python Data Types"
              disabled={loading}
            />
          </div>

          <button
            type="submit"
            className="btn btn-primary"
            disabled={loading || !topic.trim()}
          >
            {loading ? (
              <>
                <span className="spinner"></span>
                Generating...
              </>
            ) : (
              'Generate Excel'
            )}
          </button>
        </form>

        {error && (
          <div className="alert alert-error">
            <span className="alert-icon">⚠️</span>
            {error}
          </div>
        )}

        {fileId && downloadUrl && (
          <div className="success-container">
            <div className="alert alert-success">
              <span className="alert-icon">✓</span>
              Excel file generated successfully!
            </div>
            <div className="action-buttons">
              <button
                className="btn btn-success"
                onClick={handleDownload}
              >
                Download Excel File
              </button>
              <button
                className="btn btn-secondary"
                onClick={handleReset}
              >
                Generate Another
              </button>
            </div>
          </div>
        )}

        <footer className="footer">
          <p>Powered by Mock Data • Built with React & FastAPI</p>
        </footer>
      </div>
    </div>
  );
}

export default ExcelGenerator;
