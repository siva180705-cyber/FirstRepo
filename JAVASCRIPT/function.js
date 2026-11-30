// function
function mult (a,b){
    return a * b 
}
console.log (mult(5,5))


// arrow function
const adds = (a,b,c) => {
    return (a+b+c)
}
console.log (adds(2,3,4))


// default parameter
function greet (name = "saravanan"){
    return `Hello ${name}`
}
console.log (greet())
console.log (greet("siva"))


// rest parameter
function add (...number){
    return number.reduce((a,b) => a+b,0)
}
console.log(add(2,3,4,5))


// spread operator
let arr1  = [1,2,3]
let arr2 = [...arr1,4,5,6]
console.log(arr2)