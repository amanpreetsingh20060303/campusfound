// script.js

document.addEventListener('DOMContentLoaded', () => {
    // File Upload Preview
    const fileInput = document.getElementById('image-upload');
    const previewContainer = document.getElementById('image-preview');
    
    if (fileInput && previewContainer) {
        fileInput.addEventListener('change', function(e) {
            const file = this.files[0];
            if (file) {
                const reader = new FileReader();
                reader.onload = function(e) {
                    previewContainer.style.backgroundImage = `url(${e.target.result})`;
                    previewContainer.style.display = 'block';
                    previewContainer.innerHTML = ''; // Remove icon
                }
                reader.readAsDataURL(file);
            }
        });
    }

    // Scroll Animation Observer
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    });

    // Optional: Attach to elements if we want scroll reveals later
    // document.querySelectorAll('.glass-card').forEach(el => observer.observe(el));
});
