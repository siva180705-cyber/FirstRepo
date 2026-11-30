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



// function siva(){
//   return(
//     <div>
//       <h1>Welcome to React</h1>
//       <p>Learning jsx is eady</p>
//     </div>
//   )
// }
// export default siva

// function App() {
//   const studentName = "Saravanan";

//   const python = 85;
//   const javascript = 90;
//   const database = 80;

//   const total = python + javascript + database;

//   const percentage = (total / 300) * 100;

//   return (
//     <div>
//       <h1>Student Mark Sheet</h1>
//       <h2>Name: {studentName}</h2>

//       <p>Python: {python}</p>

//       <p>JavaScript: {javascript}</p>

//       <p>Database: {database}</p>

//       <h3>Total Marks: {total} / 300</h3>

//       <h3>Percentage: {percentage.toFixed(2)}%</h3>
//     </div>
//   );
// }
// export default App;




// import "./App.css";

// function App() {
//   const employee = {
//     name: "Karthik",
//     role: "Python Developer",
//     department: "Software Development",
//     experience: 3
//   };

//   return (
//     <div className="container">
//       <div className="employee-card">
//         <h1>Employee Profile</h1>
//         <h2>{employee.name}</h2>

//         <p>
//           <strong>Role:</strong> {employee.role}
//         </p>

//         <p>
//           <strong>Department:</strong> {employee.department}
//         </p>

//         <p>
//           <strong>Experience:</strong> {employee.experience} years
//         </p>
//       </div>
//     </div>
//   );
// }

// export default App;



// function App() {
//   const students = [
//     {
//       id: 1,
//       name: "Arun",
//       course: "Python Full Stack"
//     },
//     {
//       id: 2,
//       name: "Priya",
//       course: "Python Full Stack"
//     },
//     {
//       id: 3,
//       name: "Karthik",
//       course: "Python Full Stack"
//     }
//   ];

//   return (
//     <div>
//       <h1>Student List</h1>

//       {students.map((student) => (
//         <div key={student.id}>
//           <h2>{student.name}</h2>
//           <p>Course: {student.course}</p>
//           <hr />
//         </div>
//       ))}
//     </div>
//   );
// }

// export default App;


// import React ,{ useState } from "react"
// import Saravanan from "./child"
// function Siva(){
//   const [age , setAge] = useState(23)
//   return(
//     <div style = {{textAlign: "center",marginTop: "50px"}}>
//       <h1>React state props exaple</h1>
//       <Saravanan name = "siva" age ={age}/>
//       <button onClick={()=>setAge(Age + 1)}>Increase Age</button>
//     </div>

//   )
// }
// export default Siva



// import { useEffect, useState } from "react";
// function WindowWidth() {
//   const [Width, setWidth] = useState(Window.innerWidth)
//   useEffect(() => {
//     const handleResize = () => setWidth(Window.innerWidth)

//     window.addEventListener(resizeBy, handleResize)

//     return () => {
//       window.removeEventListener("resize", handleResize)
//     }
//   }[])
//   return <p>Window Width: {Width}px </p>
// }
// export default WindowWidth;



// import React, {useEffect} from "react";


// function Mycomponent()
// {
// useEffect(()=>
//   {console.log("component has mounted");
// return ()=>
// {
//   console.log("Unmount");
// };
// },[]);

// return<div>Hello</div>;
// }
// export default Mycomponent


// import { Routes, Route, Link } from "react-router-dom"

// import Home from "./pages/Home"
// import About from "./pages/About"
// import Contact from "./pages/contact"
// import NotFound from "./pages/Notfound"

// function App() {
//     return (
//         <>
//             <nav>
//                 <Link to="/">Home</Link>
//                 <Link to="/About">About</Link>
//                 <Link to="/contact">Contact</Link>
//             </nav>
//             <hr />
//             <Routes>
//                 <Route path="/" element={<Home />} />
//                 <Route path="/About" element={<About />} />
//                 <Route path="/contact" element={<Contact />} />
//                 <Route path="*" element={<NotFound />} />
//             </Routes>

//         </>
//     )
// }
// export default App



// function App(){
//     const employee_name = "saravanan"
//     const ID = "102"
//     const  salary ="20000"
//     return(
//         <div>
//             <h1>Employee Dashboard</h1>
//         <h2>Employee_Name:   {employee_name}</h2>
//         <h2>Employee_ID:   {ID}</h2>
//         <h2>Employee_Salary:    {salary}</h2>
//         </div>

//     )
// }
// export default App


// function App() {
//     return (
//         <>
//             <h1>Employee Dashboard</h1>
//             <div>
//                 <h2>saravanan</h2>
//                 <p>ID :  101</p>
//                 <P>Designation : Developer</P>
//                 <p>Salary  :  10000</p>
//             </div>

//             <div>
//                 <h2>siva</h2>
//                 <p>ID :  102</p>
//                 <P>Designation : Developer</P>
//                 <p>Salary  :  20000</p>
//             </div>

//             <div>
//                 <h2>Ajay</h2>
//                 <p>ID :  101</p>
//                 <P>Designation : Developer</P>
//                 <p>Salary  :  25000</p>
//             </div>

//         </>
//     )
// }
// export default App

// function App() {
//     return (
//         <>
//             <h1>Employee Dashboard</h1>

//             <div>
//                 <h2>Saravanan</h2>
//                 <p>ID : 101</p>
//                 <p>Designation : Developer</p>
//                 <p>Salary : 10000</p>
//             </div>

//             <div>
//                 <h2>Siva</h2>
//                 <p>ID : 102</p>
//                 <p>Designation : Developer</p>
//                 <p>Salary : 20000</p>
//             </div>

//             <div>
//                 <h2>Ajay</h2>
//                 <p>ID : 103</p>
//                 <p>Designation : Developer</p>
//                 <p>Salary : 25000</p>
//             </div>
//         </>
//     );
// }

// export default App;



// 1.
// function App() {
//   return (
//     <>
//       <h1>Employee Dashboard</h1>

//       <div>

//         <div>
//           <h2>Saravanan</h2>
//           <p>ID : 101</p>
//           <p>Designation : Developer</p>
//           <p>Salary : 20000</p>
//         </div>

//         <div>
//           <h2>Siva</h2>
//           <p>ID : 102</p>
//           <p>Designation : Manager</p>
//           <p>Salary : 30000</p>
//         </div>

//         <div>
//           <h2>Arun</h2>
//           <p>ID : 103</p>
//           <p>Designation : Designer</p>
//           <p>Salary : 25000</p>
//         </div>

//       </div>
//     </>
//   );
// }

// export default App;


// 2.

// function Student(props) {
//   const total = props.mark1 + props.mark2 + props.mark3;
//   return (
//     <div>
//       <h2>{props.name}</h2>
//       <p>Roll No : {props.roll}</p>
//       <p>Total Marks : {total}</p>
//     </div>
//   );
// }
// function App() {
//   return (
//     <>
//       <h1>Student Marks</h1>

//       <Student name="Arun"roll="101"mark1={80}mark2={85}mark3={90} />

//       <Student name="Siva"roll="102"mark1={70}mark2={80}mark3={90} />

//       <Student name="Ravi"roll="103"mark1={75}mark2={85}mark3={80} />

//       <Student name="Kumar"roll="104"mark1={90}mark2={85}mark3={95} />

//       <Student name="Mani"roll="105"mark1={60}mark2={70}mark3={80} />
//     </>
//   );
// }
// export default App;


// 4.

import { useState, useEffect } from "react";

function App() {
  const [time, setTime] = useState(new Date());
  useEffect(() => {
    const timer = setInterval(() => {
      setTime(new Date());
    }, 1000);

    return () => {
      clearInterval(timer);
    };
  }, []);
  return (
    <>
      <h1>Digital Clock</h1>
      <h2>
        {time.getHours().toString().padStart(2, "0")} :
        {time.getMinutes().toString().padStart(2, "0")} :
        {time.getSeconds().toString().padStart(2, "0")}
      </h2>
    </>
  );
}

export default App;







