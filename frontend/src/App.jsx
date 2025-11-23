import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import Home from './pages/Home';
import DoctorMode from './pages/DoctorMode';
import './App.css';

function App() {
  return (
    <Router>
      <div className="app">
        <nav className="navbar">
          <div className="nav-container">
            <Link to="/" className="nav-logo">
              🏥 Diabetes AI
            </Link>
            <ul className="nav-menu">
              <li className="nav-item">
                <Link to="/" className="nav-link">
                  Home
                </Link>
              </li>
              <li className="nav-item">
                <Link to="/doctor-mode" className="nav-link">
                  Doctor Mode
                </Link>
              </li>
            </ul>
          </div>
        </nav>

        <main className="main-content">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/doctor-mode" element={<DoctorMode />} />
          </Routes>
        </main>

        <footer className="footer">
          <p>© 2024 AI Diabetes Detection System | Powered by ML & Gemini AI</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;
