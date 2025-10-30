// GameForge JavaScript

// Loading Modal
function showLoadingModal(message = 'Génération en cours...') {
    const modal = document.createElement('div');
    modal.className = 'loading-modal';
    modal.id = 'loadingModal';
    modal.innerHTML = `
        <div class="loading-content">
            <div class="spinner-border spinner-border-lg text-primary mb-3" role="status">
                <span class="visually-hidden">Chargement...</span>
            </div>
            <h4>${message}</h4>
            <p class="text-muted">Cette opération peut prendre quelques minutes...</p>
        </div>
    `;
    document.body.appendChild(modal);
}

function hideLoadingModal() {
    const modal = document.getElementById('loadingModal');
    if (modal) {
        modal.remove();
    }
}

// Show loading modal on form submit for game creation
document.addEventListener('DOMContentLoaded', function() {
    // Game creation form
    const createForm = document.querySelector('form[action*="create"]');
    if (createForm) {
        createForm.addEventListener('submit', function(e) {
            showLoadingModal('Création de votre jeu en cours...');
        });
    }

    // Explore form
    const exploreForm = document.querySelector('form[action*="explore"]');
    if (exploreForm) {
        exploreForm.addEventListener('submit', function(e) {
            showLoadingModal('Génération d\'un jeu aléatoire...');
        });
    }

    // Favorite button functionality
    const favoriteButtons = document.querySelectorAll('.btn-favorite');
    console.log('Found favorite buttons:', favoriteButtons.length);
    favoriteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            const gameId = this.dataset.gameId;
            const url = this.dataset.url || `/${gameId}/favorite/`;
            console.log('Favorite clicked - URL:', url, 'GameID:', gameId);
            toggleFavorite(url, this);
        });
    });
});

// Toggle favorite via AJAX
function toggleFavorite(url, button) {
    console.log('Fetching URL:', url);
    fetch(url, {
        method: 'POST',
        headers: {
            'X-CSRFToken': getCookie('csrftoken'),
            'Content-Type': 'application/json',
        },
    })
    .then(response => {
        console.log('Response status:', response.status);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        console.log('Response data:', data);
        if (data.success) {
            // Update button appearance
            const icon = button.querySelector('i');
            if (data.is_favorited) {
                button.classList.add('active');
                icon.classList.remove('bi-heart');
                icon.classList.add('bi-heart-fill');
                button.innerHTML = '<i class="bi bi-heart-fill"></i> Retirer des favoris';
            } else {
                button.classList.remove('active');
                icon.classList.remove('bi-heart-fill');
                icon.classList.add('bi-heart');
                button.innerHTML = '<i class="bi bi-heart"></i> Ajouter aux favoris';
            }
            
            // Show toast notification
            showToast(data.message);
        } else {
            showToast('Erreur: ' + (data.error || 'Opération échouée'), 'danger');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showToast('Erreur lors de l\'opération: ' + error.message, 'danger');
    });
}

// Get CSRF token from cookies
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Show toast notification
function showToast(message, type = 'success') {
    const toast = document.createElement('div');
    toast.className = `alert alert-${type} position-fixed top-0 end-0 m-3`;
    toast.style.zIndex = '10000';
    toast.textContent = message;
    document.body.appendChild(toast);
    
    setTimeout(() => {
        toast.remove();
    }, 3000);
}

// Confirm delete
function confirmDelete(gameName) {
    return confirm(`Êtes-vous sûr de vouloir supprimer "${gameName}" ? Cette action est irréversible.`);
}

// Auto-hide alerts after 5 seconds
document.addEventListener('DOMContentLoaded', function() {
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
});

