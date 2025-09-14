document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        const alerts = document.querySelectorAll('.alert');
        alerts.forEach(alert => {
            const bsAlert = new bootstrap.Alert(alert);
            if (bsAlert) {
                bsAlert.close();
            }
        });
    }, 5000);

    // Add animation classes when elements come into view
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -100px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
            }
        });
    }, observerOptions);

    
    document.querySelectorAll('.card').forEach(card => {
        observer.observe(card);
    });

    
    const progressBars = document.querySelectorAll('.progress-bar');
    progressBars.forEach(bar => {
        const width = bar.style.width;
        bar.style.width = '0%';
        setTimeout(() => {
            bar.style.width = width;
        }, 500);
    });

   
    const forms = document.querySelectorAll('.needs-validation');
    forms.forEach(form => {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });

    
    const searchInput = document.querySelector('#collegeSearch');
    if (searchInput) {
        searchInput.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase();
            const collegeCards = document.querySelectorAll('.college-card');
            
            collegeCards.forEach(card => {
                const collegeName = card.querySelector('.card-title').textContent.toLowerCase();
                const collegeCity = card.querySelector('.card-text').textContent.toLowerCase();
                
                if (collegeName.includes(searchTerm) || collegeCity.includes(searchTerm)) {
                    card.style.display = 'block';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    }

    
    const questionCards = document.querySelectorAll('.question-card');
    questionCards.forEach((card, index) => {
        const radioButtons = card.querySelectorAll('input[type="radio"]');
        radioButtons.forEach(radio => {
            radio.addEventListener('change', function() {
                card.classList.add('completed');
                updateTestProgress();
            });
        });
    });

    function updateTestProgress() {
        const totalQuestions = questionCards.length;
        const completedQuestions = document.querySelectorAll('.question-card.completed').length;
        const progressPercentage = (completedQuestions / totalQuestions) * 100;
        
        const progressBar = document.querySelector('#testProgress');
        if (progressBar) {
            progressBar.style.width = progressPercentage + '%';
            progressBar.setAttribute('aria-valuenow', progressPercentage);
        }
    }

    
    const streamFilter = document.querySelector('#streamFilter');
    const cityFilter = document.querySelector('#cityFilter');
    
    if (streamFilter && cityFilter) {
        [streamFilter, cityFilter].forEach(filter => {
            filter.addEventListener('change', filterColleges);
        });
    }

    function filterColleges() {
        const selectedStream = streamFilter ? streamFilter.value : '';
        const selectedCity = cityFilter ? cityFilter.value : '';
        const collegeCards = document.querySelectorAll('.college-card');
        
        collegeCards.forEach(card => {
            const cardStream = card.dataset.stream;
            const cardCity = card.dataset.city;
            
            const streamMatch = !selectedStream || cardStream === selectedStream;
            const cityMatch = !selectedCity || cardCity === selectedCity;
            
            if (streamMatch && cityMatch) {
                card.style.display = 'block';
                card.classList.add('fade-in');
            } else {
                card.style.display = 'none';
            }
        });
    }

   
    const workshopButtons = document.querySelectorAll('.workshop-register');
    workshopButtons.forEach(button => {
        button.addEventListener('click', function() {
            const workshopTitle = this.dataset.workshop;
            
            
            const confirmModal = new bootstrap.Modal(document.getElementById('confirmModal'));
            document.getElementById('confirmMessage').textContent = 
                `Are you sure you want to register for "${workshopTitle}"?`;
            confirmModal.show();
        });
    });

    
    const printButton = document.querySelector('#printResults');
    if (printButton) {
        printButton.addEventListener('click', function() {
            window.print();
        });
    }

   
    const navbarToggler = document.querySelector('.navbar-toggler');
    if (navbarToggler) {
        navbarToggler.addEventListener('click', function() {
            this.classList.toggle('collapsed');
        });
    }

   
    const backToTopButton = document.createElement('button');
    backToTopButton.innerHTML = '<i class="fas fa-chevron-up"></i>';
    backToTopButton.className = 'btn btn-primary btn-floating';
    backToTopButton.id = 'backToTop';
    backToTopButton.style.cssText = `
        position: fixed;
        bottom: 20px;
        right: 20px;
        width: 50px;
        height: 50px;
        border-radius: 50%;
        display: none;
        z-index: 1000;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    `;
    
    document.body.appendChild(backToTopButton);

    window.addEventListener('scroll', function() {
        if (window.pageYOffset > 300) {
            backToTopButton.style.display = 'block';
        } else {
            backToTopButton.style.display = 'none';
        }
    });

    backToTopButton.addEventListener('click', function() {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });

    // Loading states for buttons
    // const submitButtons = document.querySelectorAll('button[type="submit"]');
    // submitButtons.forEach(button => {
    //     button.addEventListener('click', function() {
    //         if (this.form && this.form.checkValidity()) {
    //             this.innerHTML = '<span class="spinner-border spinner-border-sm" role="status"></span> Processing...';
    //             this.disabled = true;
    //         }
    //     });
    // });

    // Enhanced form field focus effects
    const formFields = document.querySelectorAll('.form-control, .form-select');
    formFields.forEach(field => {
        field.addEventListener('focus', function() {
            this.parentElement.classList.add('focused');
        });
        
        field.addEventListener('blur', function() {
            this.parentElement.classList.remove('focused');
            if (this.value) {
                this.parentElement.classList.add('has-value');
            } else {
                this.parentElement.classList.remove('has-value');
            }
        });
    });
});


function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    notification.style.cssText = 'top: 100px; right: 20px; z-index: 1050; min-width: 300px;';
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.remove();
    }, 5000);
}

function formatDate(date) {
    return new Date(date).toLocaleDateString('en-IN', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    });
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showNotification('Copied to clipboard!', 'success');
    });
}


function getStreamColor(stream) {
    const colors = {
        'science': 'primary',
        'arts': 'success',
        'commerce': 'warning'
    };
    return colors[stream] || 'secondary';
}