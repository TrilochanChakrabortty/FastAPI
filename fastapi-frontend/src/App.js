import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Login from "./pages/login";
import Blogs from "./pages/blog";
import CreateBlog from "./pages/createblog";

function App() {
  return (
    <Router>
      <Routes>
        {/* DEFAULT PAGE */}
        <Route path="/" element={<Login />} />

        {/* OTHER PAGES */}
        <Route path="/blogs" element={<Blogs />} />
        <Route path="/create" element={<CreateBlog />} />
      </Routes>
    </Router>
  );
}

export default App;
