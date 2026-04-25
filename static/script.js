let currentInput = '0';
let previousInput = '';
let operator = null;

const display = document.getElementById('display');

function updateDisplay() {
    display.innerText = currentInput;
}

function appendNumber(number) {
    if (currentInput === '0' && number !== '.') {
        currentInput = number;
    } else {
        currentInput += number;
    }
    updateDisplay();
}

function clearDisplay() {
    currentInput = '0';
    previousInput = '';
    operator = null;
    updateDisplay();
}

function setOperator(op) {
    if (operator !== null) {
        calculate();
    }
    previousInput = currentInput;
    currentInput = '0';
    operator = op;
}

async function setScientific(func) {
    const a = parseFloat(currentInput);
    let endpoint = '';

    switch (func) {
        case 'sin': endpoint = '/api/scientific/sin'; break;
        case 'cos': endpoint = '/api/scientific/cos'; break;
        case 'tan': endpoint = '/api/scientific/tan'; break;
        case 'log': endpoint = '/api/scientific/log'; break;
        case 'ln': endpoint = '/api/scientific/ln'; break;
    }

    try {
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ a })
        });

        const data = await response.json();

        if (response.ok) {
            currentInput = data.result.toString();
        } else {
            currentInput = 'Error: ' + data.error;
        }
    } catch (error) {
        currentInput = 'Error';
    }
    updateDisplay();
}

async function calculate() {
    if (operator === null || previousInput === '') return;

    const a = parseFloat(previousInput);
    const b = parseFloat(currentInput);
    let endpoint = '';

    switch (operator) {
        case '+': endpoint = '/api/add'; break;
        case '-': endpoint = '/api/subtract'; break;
        case '*': endpoint = '/api/multiply'; break;
        case '/': endpoint = '/api/divide'; break;
        case '^': endpoint = '/api/power'; break;
        case 'sqrt': endpoint = '/api/sqrt'; break;
    }

    try {
        const body = operator === 'sqrt' ? { a } : { a, b };
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(body)
        });

        const data = await response.json();

        if (response.ok) {
            currentInput = data.result.toString();
        } else {
            currentInput = 'Error: ' + data.error;
        }
    } catch (error) {
        currentInput = 'Error';
    }

    operator = null;
    previousInput = '';
    updateDisplay();
}
