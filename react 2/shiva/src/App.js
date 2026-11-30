// import logo from './logo.svg';
// import './App.css';

// function App() {
//   return (
//     <div className="App">
//       <header className="App-header">
//         <img src={logo} className="App-logo" alt="logo" />
//         <p>
//           Edit <code>src/App.js</code> and save to reload.
//         </p>
//         <a
//           className="App-link"
//           href="https://reactjs.org"
//           target="_blank"
//           rel="noopener noreferrer"
//         >
//           Learn React
//         </a>
//       </header>
//     </div>
//   );
// }

// export default App;

import { Routes, Route, Link } from "react-router-dom"

import Home from "./pages/Home"
import About from "./pages/About"
import Contact from "./pages/Contact"
import NotFound from "./pages/Notfound"
function App() {
    return (
        <>
            <nav>
                <Link to="/">Home</Link> 
                <Link to="/About">About</Link> 
                <Link to="/contact">Contact</Link>
            </nav>
            <hr />
            <Routes>
                <Route path="/"element={<Home/>}/>
                <Route path="/About"element={<About/>}/>
                <Route path="/contact"element={<Contact/>}/>
                <Route path="*"element={<NotFound/>}/>
            </Routes>   
        </>
    )
}
export default App
