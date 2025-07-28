import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import NavBar from "./components/NavBar";
import RenderPlayer from "./pages/Player";
import Home from "./pages/Home";
import { lebronData, caitlinData } from "./constants/PlayerConstants";

function App() {
  return (
    <Router>
      <div>
        <NavBar brandName="Basketball Stats" player1={lebronData.name} player2={caitlinData.name} />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path={`/${lebronData.name}`} element={<RenderPlayer player={lebronData} />} />
          <Route path={`/${caitlinData.name}`} element={<RenderPlayer player={caitlinData} />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
