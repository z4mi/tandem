import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout';
import CaseList from './pages/CaseList';
import About from './pages/About';
import CaseDetail from './pages/CaseDetail';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<CaseList />} />
          <Route path="about" element={<About />} />
          <Route path="case/:id" element={<CaseDetail />} />
        </Route>
      </Routes>
    </Router>
  );
}

export default App;
