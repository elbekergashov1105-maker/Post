function addOne() {
    const counterElement = document.getElementById('counter');
    let count = parseInt(counterElement.textContent);
    count += 1;
    counterElement.textContent = count;
}