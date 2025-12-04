// make windows draggable
const windows = document.getElementsByClassName('window');
Array.from(windows).forEach(win => {
    let isDragging = false;
    let offsetX, offsetY;

    const titleBar = win.querySelector('.title-bar');
    titleBar.addEventListener('mousedown', (e) => {
        isDragging = true;
        // Get the window's bounding rect to calculate offset correctly
        const rect = win.getBoundingClientRect();
        offsetX = e.clientX - rect.left;
        offsetY = e.clientY - rect.top;
        win.style.zIndex = 1000; // bring to front
    });

    document.addEventListener('mousemove', (e) => {
        if (isDragging) {
            win.style.left = (e.clientX - offsetX) + 'px';
            win.style.top = (e.clientY - offsetY) + 'px';
        }
    });

    document.addEventListener('mouseup', () => {
        isDragging = false;
    });
});

// prevent text selection during drag
document.addEventListener('selectstart', (e) => {
    if (Array.from(windows).some(win => win.style.zIndex == 1000)) {
        e.preventDefault();
    }
});

// prevent window from going outside viewport on drag end
Array.from(windows).forEach(win => {
    win.addEventListener('mouseup', () => {
        const rect = win.getBoundingClientRect();
        if (rect.left < 0) win.style.left = '0px';
        if (rect.top < 0) win.style.top = '0px';
        if (rect.right > window.innerWidth) win.style.left = (window.innerWidth - rect.width) + 'px';
        if (rect.bottom > window.innerHeight) win.style.top = (window.innerHeight - rect.height) + 'px';
    });
});