let a= 10;
a = 20;

const b = 20;

let name = 'John';
let surname = "Doe";

let isChecked = true;
let isChecked2 = false;

let something = null;


let myVar;
// underfined;

let myObject = {
    a: 1,
    name: 'Bob',
    age: 13
};

console.log(myObject);

// if () {}
// for () {}

function func(e) {
    console.log(e)
};

func('Jack');

let greetingsFunc = () => {console.log('Arrowed function')};
greetingsFunc();

(() => {console.log('arrow 2')})()

// let userName = prompt('Enter your username')
//
// console.log(`Hello ${userName}`)
// alert(`Hello ${userName}`)

console.log(("b" + "a" + + "a" + "a").toLowerCase())

let x = 1
let y = '1'

console.log(x == y)
// = true
console.log(x === y)
// =false

// and = &&
// or = ||
// of = in

console.log(Number('1'))
console.log(String(123))
console.log(parseInt('12345'))

console.log(parseInt('sadadas5165163dadawdaw516161'))
console.log(parseFloat("41242144.35253215616186fsfesfesf"))

// let myNumber = 123
// myNumber.toString()
// let userInput = prompt('How old are you')
// let userAge = parseInt(userInput)
// if (userAge < 18 && userAge > 0) {
//     alert('you are too young');
// } else if (userAge > 150 || userAge < 0) {
//     alert('dont lie to me young man');
// } else {
//     alert('OK');
// };
//
// for (let i = 0; i <5; i++) {
//     console.log(i)
// }

let products = ['milk', 'banana', 'bread', NaN,  false]
for (let product of products) {
    console.log(product)
}
let i = 0
while (i < 5) {
    console.log(i)
    i++
}