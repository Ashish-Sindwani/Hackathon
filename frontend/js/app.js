// Global variables
let allOffers = [];
let allPartners = [];
let allCategories = [];
let currentUser = null;

// Initialize app
document.addEventListener('DOMContentLoaded', async () => {
    checkAuthentication();
    await loadInitialData();
});

// Authentication Management
function checkAuthentication() {
    const token = localStorage.getItem('token');
    const authButtons = document.getElementById('authButtons');
    const userInfo = document.getElementById('userInfo');
    const logoutNavItem = document.getElementById('logoutNavItem');

    if (token) {
        authButtons.style.display = 'none';
        userInfo.style.display = 'block';
        logoutNavItem.style.display = 'block';
        // Load user info asynchronously
        loadUserInfo().catch(error => {
            console.error('Failed to load user info, clearing token');
            api.clearToken();
            checkAuthentication(); // Re-check with cleared token
        });
    } else {
        authButtons.style.display = 'flex';
        userInfo.style.display = 'none';
        logoutNavItem.style.display = 'none';
        currentUser = null;
    }
}

async function loadUserInfo() {
    try {
        const userData = await api.getProfile();
        currentUser = userData;
        if (userData.email) {
            document.getElementById('userEmail').textContent = userData.email;
        }
        return userData;
    } catch (error) {
        console.error('Error loading user info:', error);
        // Don't throw - just log and continue
        // The dashboard can still work without user profile in some cases
        return null;
    }
}

// Handle Login
async function handleLogin(event) {
    event.preventDefault();
    const email = document.getElementById('loginEmail').value;
    const password = document.getElementById('loginPassword').value;

    try {
        const response = await api.login(email, password);
        api.setToken(response.token);
        
        // Let checkAuthentication handle loading user info
        closeLoginModal();
        checkAuthentication();
        showAlert('Login successful!', 'success');
        showHome();
    } catch (error) {
        showAlert(error.message || 'Login failed', 'error');
    }
}

// Handle Register
async function handleRegister(event) {
    event.preventDefault();
    const userData = {
        first_name: document.getElementById('registerFirstName').value,
        last_name: document.getElementById('registerLastName').value,
        email: document.getElementById('registerEmail').value,
        password: document.getElementById('registerPassword').value,
        phone_number: document.getElementById('registerPhone').value,
    };

    try {
        await api.register(userData);
        closeRegisterModal();
        showAlert('Registration successful! Please log in.', 'success');
        switchToLogin();
    } catch (error) {
        showAlert(error.message, 'error');
    }
}

// Handle Profile Update
async function handleUpdateProfile(event) {
    event.preventDefault();
    const userData = {
        first_name: document.getElementById('editFirstName').value,
        last_name: document.getElementById('editLastName').value,
        email: document.getElementById('editEmail').value,
        phone_number: document.getElementById('editPhone').value,
    };

    try {
        await api.updateProfile(userData);
        closeEditProfileModal();
        currentUser = userData;
        showAlert('Profile updated successfully!', 'success');
        loadDashboard();
    } catch (error) {
        showAlert(error.message, 'error');
    }
}

function logout() {
    api.clearToken();
    currentUser = null;
    checkAuthentication();
    showHome();
    showAlert('Logged out successfully', 'success');
}

// Modal Management
function showLoginModal() {
    document.getElementById('loginModal').style.display = 'flex';
}

function closeLoginModal() {
    document.getElementById('loginModal').style.display = 'none';
    document.getElementById('loginForm').reset();
}

function showRegisterModal() {
    document.getElementById('registerModal').style.display = 'flex';
}

function closeRegisterModal() {
    document.getElementById('registerModal').style.display = 'none';
    document.getElementById('registerForm').reset();
}

function switchToRegister() {
    closeLoginModal();
    showRegisterModal();
}

function switchToLogin() {
    closeRegisterModal();
    showLoginModal();
}

function showEditProfileModal() {
    if (!currentUser) return;
    document.getElementById('editFirstName').value = currentUser.first_name || '';
    document.getElementById('editLastName').value = currentUser.last_name || '';
    document.getElementById('editEmail').value = currentUser.email || '';
    document.getElementById('editPhone').value = currentUser.phone_number || '';
    document.getElementById('editProfileModal').style.display = 'flex';
}

function closeEditProfileModal() {
    document.getElementById('editProfileModal').style.display = 'none';
    document.getElementById('editProfileForm').reset();
}

function closeOfferDetailsModal() {
    document.getElementById('offerDetailsModal').style.display = 'none';
}

function closePartnerDetailsModal() {
    document.getElementById('partnerDetailsModal').style.display = 'none';
}

// Close modals on outside click
window.onclick = function (event) {
    let modal = document.getElementById('loginModal');
    if (event.target === modal) modal.style.display = 'none';

    modal = document.getElementById('registerModal');
    if (event.target === modal) modal.style.display = 'none';

    modal = document.getElementById('editProfileModal');
    if (event.target === modal) modal.style.display = 'none';

    modal = document.getElementById('offerDetailsModal');
    if (event.target === modal) modal.style.display = 'none';

    modal = document.getElementById('partnerDetailsModal');
    if (event.target === modal) modal.style.display = 'none';
};

// Navigation
function showSection(sectionId) {
    // Hide all sections
    document.querySelectorAll('.section').forEach((section) => {
        section.style.display = 'none';
    });

    // Show selected section
    const section = document.getElementById(sectionId);
    if (section) {
        section.style.display = 'block';
    }

    // Update nav links
    document.querySelectorAll('.nav-link').forEach((link) => {
        link.classList.remove('active');
    });
}

function showHome() {
    showSection('home');
    document.querySelector('.nav-link[href="#home"]').classList.add('active');
}

function showOffers() {
    showSection('offers');
    document.querySelector('.nav-link[href="#offers"]').classList.add('active');
    loadOffers();
}

function showPartners() {
    showSection('partners');
    document.querySelector('.nav-link[href="#partners"]').classList.add('active');
    loadPartners();
}

function toggleDashboard() {
    const token = localStorage.getItem('token');
    if (!token) {
        showAlert('Please log in to access dashboard', 'warning');
        showLoginModal();
        return;
    }
    showSection('dashboard');
    loadDashboard();
}

// Data Loading
async function loadInitialData() {
    try {
        await Promise.all([loadCategories()]);
        showHome();
    } catch (error) {
        console.error('Error loading initial data:', error);
    }
}

async function loadOffers() {
    try {
        allOffers = await api.getAllOffers();
        renderOffers(allOffers);
        await loadCategories();
    } catch (error) {
        showAlert(error.message, 'error');
    }
}

async function loadPartners() {
    try {
        allPartners = await api.getAllPartners();
        renderPartners(allPartners);
    } catch (error) {
        showAlert(error.message, 'error');
    }
}

async function loadCategories() {
    try {
        allCategories = await api.getAllCategories();
        populateCategoryFilter();
    } catch (error) {
        console.error('Error loading categories:', error);
    }
}

async function loadDashboard() {
    const token = localStorage.getItem('token');
    if (!token) {
        showAlert('Please log in to access dashboard', 'warning');
        showLoginModal();
        return;
    }

    try {
        // Load all data in parallel
        await Promise.all([
            loadCategories().catch(e => console.error('Category load error:', e)),
            loadOffers().catch(e => console.error('Offer load error:', e)),
            loadPartners().catch(e => console.error('Partner load error:', e))
        ]);
        
        // Load dashboard-specific content (don't block on errors)
        if (currentUser) {
            loadUserProfile().catch(e => console.error('Profile load error:', e));
            loadUserRedemptions().catch(e => console.error('Redemptions load error:', e));
        }
        
        // Always load these - they use allOffers and allPartners
        loadDashboardStats().catch(e => console.error('Stats load error:', e));
        loadRecentOffers().catch(e => console.error('Recent offers load error:', e));
        loadFeaturedPartners().catch(e => console.error('Featured partners load error:', e));
        loadCategoryBreakdown().catch(e => console.error('Category breakdown load error:', e));
    } catch (error) {
        console.error('Dashboard load error:', error);
        showAlert('Failed to load some dashboard data', 'warning');
    }
}

async function loadUserProfile() {
    try {
        const userData = await api.getProfile();
        currentUser = userData;

        const profileInfo = document.getElementById('profileInfo');
        profileInfo.innerHTML = `
            <div class="card-field">
                <span class="card-label">Name:</span>
                <span class="card-value">${userData.first_name} ${userData.last_name}</span>
            </div>
            <div class="card-field">
                <span class="card-label">Email:</span>
                <span class="card-value">${userData.email}</span>
            </div>
            <div class="card-field">
                <span class="card-label">Phone:</span>
                <span class="card-value">${userData.phone_number || 'Not provided'}</span>
            </div>
            <div class="card-field">
                <span class="card-label">Status:</span>
                <span class="card-value status-active">Active</span>
            </div>
        `;
    } catch (error) {
        console.error('Error loading profile:', error);
    }
}

async function loadUserRedemptions() {
    try {
        const redemptions = await api.getUserRedemptions();

        const redemptionsList = document.getElementById('redemptionsList');
        if (!redemptions || redemptions.length === 0) {
            redemptionsList.innerHTML = '<p>No redemptions yet.</p>';
            return;
        }

        let html = '<div style="display:flex;flex-direction:column;gap:1rem;">';
        redemptions.forEach((redemption) => {
            html += `
                <div style="border:1px solid var(--border-color);padding:1rem;border-radius:0.5rem;">
                    <div class="card-field">
                        <span class="card-label">Offer:</span>
                        <span class="card-value">${redemption.offer_title || 'N/A'}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Status:</span>
                        <span class="card-value status-${redemption.status.toLowerCase()}">${redemption.status}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Redeemed At:</span>
                        <span class="card-value">${new Date(redemption.created_at).toLocaleDateString()}</span>
                    </div>
                </div>
            `;
        });
        html += '</div>';
        redemptionsList.innerHTML = html;
    } catch (error) {
        console.error('Error loading redemptions:', error);
    }
}

// Helper function to get sample image for offers
function getOfferImage(title) {
    const title_lower = title.toLowerCase();
    
    if (title_lower.includes('electric') || title_lower.includes('light') || title_lower.includes('led')) {
        return 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 200 200%22%3E%3Crect fill=%22%231b7a3f%22 width=%22200%22 height=%22200%22/%3E%3Ccircle cx=%22100%22 cy=%22100%22 r=%2250%22 fill=%22%23FFD700%22/%3E%3Ccircle cx=%22100%22 cy=%22100%22 r=%2240%22 fill=%22%23FFF%22 opacity=%220.3%22/%3E%3Ctext x=%22100%22 y=%22120%22 font-size=%2240%22 text-anchor=%22middle%22%3E💡%3C/text%3E%3C/svg%3E';
    } else if (title_lower.includes('water') || title_lower.includes('filter') || title_lower.includes('pump')) {
        return 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 200 200%22%3E%3Crect fill=%221b7a3f%22 width=%22200%22 height=%22200%22/%3E%3Cpath d=%22M100 40 C100 40 80 80 80 110 C80 130 90 140 100 140 C110 140 120 130 120 110 C120 80 100 40 100 40%22 fill=%2200B4D8%22/%3E%3Ctext x=%22100%22 y=%22150%22 font-size=%2240%22 text-anchor=%22middle%22%3E💧%3C/text%3E%3C/svg%3E';
    } else if (title_lower.includes('solar') || title_lower.includes('renewable') || title_lower.includes('green')) {
        return 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 200 200%22%3E%3Crect fill=%221b7a3f%22 width=%22200%22 height=%22200%22/%3E%3Crect x=%2240%22 y=%2240%22 width=%2360%22 height=%2260%22 fill=%22%23FFB700%22/%3E%3Crect x=%22100%22 y=%2240%22 width=%2260%22 height=%2260%22 fill=%22%23FFD700%22/%3E%3Ccircle cx=%22100%22 cy=%2270%22 r=%2230%22 fill=%22%23FFF%22 opacity=%220.2%22/%3E%3Ctext x=%22100%22 y=%22150%22 font-size=%2240%22 text-anchor=%22middle%22%3E☀️%3C/text%3E%3C/svg%3E';
    } else if (title_lower.includes('meter') || title_lower.includes('smart') || title_lower.includes('monitor')) {
        return 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 200 200%22%3E%3Crect fill=%221b7a3f%22 width=%22200%22 height=%22200%22/%3E%3Crect x=%2240%22 y=%2240%22 width=%22120%22 height=%22120%22 fill=%22%23E8E8E8%22 stroke=%22%231b7a3f%22 stroke-width=%222%22/%3E%3Ccircle cx=%22100%22 cy=%22100%22 r=%2230%22 fill=%222ba84e%22/%3E%3Ctext x=%22100%22 y=%22150%22 font-size=%2240%22 text-anchor=%22middle%22%3E📊%3C/text%3E%3C/svg%3E';
    } else if (title_lower.includes('audit') || title_lower.includes('inspection') || title_lower.includes('check')) {
        return 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 200 200%22%3E%3Crect fill=%231b7a3f%22 width=%22200%22 height=%22200%22/%3E%3Cpath d=%22M60 100 L85 125 L140 70%22 stroke=%22%23FFD700%22 stroke-width=%228%22 fill=%22none%22/%3E%3Ctext x=%22100%22 y=%22160%22 font-size=%2240%22 text-anchor=%22middle%22%3E✅%3C/text%3E%3C/svg%3E';
    } else if (title_lower.includes('heating') || title_lower.includes('ac') || title_lower.includes('cooling')) {
        return 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 200 200%22%3E%3Crect fill=%221b7a3f%22 width=%22200%22 height=%22200%22/%3E%3Crect x=%2250%22 y=%2250%22 width=%22100%22 height=%22100%22 fill=%2200B4D8%22 rx=%2210%22/%3E%3Ctext x=%22100%22 y=%22110%22 font-size=%2230%22 text-anchor=%22middle%22 fill=%22white%22%3E❄️%3C/text%3E%3Ctext x=%22100%22 y=%22160%22 font-size=%2240%22 text-anchor=%22middle%22%3E❄️%3C/text%3E%3C/svg%3E';
    } else {
        return 'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 200 200%22%3E%3Crect fill=%221b7a3f%22 width=%22200%22 height=%22200%22/%3E%3Crect x=%2230%22 y=%2230%22 width=%22140%22 height=%22140%22 fill=%222ba84e%22 rx=%2210%22/%3E%3Ctext x=%22100%22 y=%22120%22 font-size=%2250%22 text-anchor=%22middle%22%3E🎁%3C/text%3E%3C/svg%3E';
    }
}

// Helper function to get sample image for partners
function getPartnerImage(name) {
    const colors = ['#1b7a3f', '#2ba84e', '#4dc66d', '#1a3d28', '#0d4620'];
    const colorIndex = name.charCodeAt(0) % colors.length;
    const color = colors[colorIndex];
    
    return `data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 200 200%22%3E%3Crect fill=%22${encodeURIComponent(color)}%22 width=%22200%22 height=%22200%22/%3E%3Ccircle cx=%22100%22 cy=%2280%22 r=%2230%22 fill=%22%23FFF%22/%3E%3Crect x=%2240%22 y=%22120%22 width=%22120%22 height=%2260%22 fill=%22%23FFF%22/%3E%3C/svg%3E`;
}

// Render Functions
function renderOffers(offers) {
    const grid = document.getElementById('offersGrid');

    if (!offers || offers.length === 0) {
        grid.innerHTML = '<p class="text-center">No offers available</p>';
        return;
    }

    let html = '';
    offers.forEach((offer) => {
        const categoryName = getCategoryName(offer.category_id);
        const discountPercent = offer.discount_percentage || 0;
        const offerImage = getOfferImage(offer.offer_title);
        const partnerName = allPartners.find(p => p.id === offer.partner_id)?.company_name || 'Unknown Partner';

        html += `
            <div class="offer-card" onclick="viewOfferDetails(${offer.id})">
                <div class="card-image" style="height: 160px; background-image: url('${offerImage}'); background-size: cover; background-position: center;"></div>
                <div class="card-header">
                    <div class="card-title">${offer.offer_title}</div>
                    ${discountPercent > 0 ? `<span class="discount">${discountPercent}% OFF</span>` : ''}
                </div>
                <div class="card-body">
                    <div class="card-field">
                        <span class="card-label">Partner:</span>
                        <span class="card-value">${partnerName}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Description:</span>
                        <span class="card-value">${offer.offer_description?.substring(0, 80) || 'N/A'}...</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Category:</span>
                        <span class="card-value">${categoryName}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Valid Until:</span>
                        <span class="card-value">${new Date(offer.end_date).toLocaleDateString()}</span>
                    </div>
                    <div class="card-actions">
                        <button class="btn btn-primary" onclick="viewOfferDetails(${offer.id}); event.stopPropagation();">Details</button>
                        ${currentUser ? `<button class="btn btn-success" onclick="redeemOfferClick(${offer.id}); event.stopPropagation();">Redeem</button>` : ''}
                    </div>
                </div>
            </div>
        `;
    });

    grid.innerHTML = html;
}

function renderPartners(partners) {
    const grid = document.getElementById('partnersGrid');

    if (!partners || partners.length === 0) {
        grid.innerHTML = '<p class="text-center">No partners available</p>';
        return;
    }

    let html = '';
    partners.forEach((partner) => {
        const partnerImage = getPartnerImage(partner.company_name);
        
        html += `
            <div class="partner-card" onclick="viewPartnerDetails(${partner.id})">
                <div class="card-image" style="height: 160px; background-image: url('${partnerImage}'); background-size: cover; background-position: center;"></div>
                <div class="card-header">
                    <div class="card-title">${partner.company_name}</div>
                    <span class="badge">${partner.business_type || 'Partner'}</span>
                </div>
                <div class="card-body">
                    <div class="card-field">
                        <span class="card-label">Description:</span>
                        <span class="card-value">${partner.business_details?.substring(0, 80) || 'N/A'}...</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Status:</span>
                        <span class="card-value status-${partner.is_active ? 'active' : 'inactive'}">
                            ${partner.is_active ? 'Active' : 'Inactive'}
                        </span>
                    </div>
                    <div class="card-actions">
                        <button class="btn btn-primary" onclick="viewPartnerDetails(${partner.id}); event.stopPropagation();">View Details</button>
                    </div>
                </div>
            </div>
        `;
    });

    grid.innerHTML = html;
}

// Offer Details
async function viewOfferDetails(offerId) {
    try {
        const offer = await api.getOfferById(offerId);
        const categoryName = getCategoryName(offer.category_id);
        const discountPercent = offer.discount_percent || 0;

        const content = document.getElementById('offerDetailsContent');
        content.innerHTML = `
            <h2>${offer.title}</h2>
            ${discountPercent > 0 ? `<div class="discount" style="display:inline-block;margin-bottom:1rem;">${discountPercent}% DISCOUNT</div>` : ''}
            
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:2rem;margin:2rem 0;">
                <div>
                    <h3>Offer Details</h3>
                    <div class="card-field">
                        <span class="card-label">Category:</span>
                        <span class="card-value">${categoryName}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Description:</span>
                        <span class="card-value">${offer.description || 'N/A'}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Terms & Conditions:</span>
                        <span class="card-value">${offer.terms_conditions || 'N/A'}</span>
                    </div>
                </div>
                <div>
                    <h3>Validity</h3>
                    <div class="card-field">
                        <span class="card-label">Start Date:</span>
                        <span class="card-value">${new Date(offer.start_date).toLocaleDateString()}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">End Date:</span>
                        <span class="card-value">${new Date(offer.end_date).toLocaleDateString()}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Status:</span>
                        <span class="card-value status-active">Active</span>
                    </div>
                </div>
            </div>
            
            <div style="display:flex;gap:1rem;justify-content:flex-end;">
                ${currentUser ? `<button class="btn btn-success" onclick="redeemOfferModal(${offer.id});">Redeem This Offer</button>` : `<button class="btn btn-primary" onclick="showLoginModal();">Login to Redeem</button>`}
                <button class="btn" onclick="closeOfferDetailsModal();">Close</button>
            </div>
        `;

        document.getElementById('offerDetailsModal').style.display = 'flex';
    } catch (error) {
        showAlert(error.message, 'error');
    }
}

// Partner Details
async function viewPartnerDetails(partnerId) {
    try {
        const partner = await api.getPartnerById(partnerId);

        let contactsHTML = '<p>No contacts available</p>';
        try {
            const contacts = await api.getPartnerContacts(partnerId);
            if (contacts && contacts.length > 0) {
                contactsHTML = '<ul style="margin-left:1.5rem;">';
                contacts.forEach((contact) => {
                    contactsHTML += `<li>${contact.name} (${contact.contact_type}): ${contact.value}</li>`;
                });
                contactsHTML += '</ul>';
            }
        } catch (e) {
            console.log('No contacts found');
        }

        let locationsHTML = '<p>No locations available</p>';
        try {
            const locations = await api.getPartnerLocations(partnerId);
            if (locations && locations.length > 0) {
                locationsHTML = '<ul style="margin-left:1.5rem;">';
                locations.forEach((location) => {
                    locationsHTML += `<li>${location.address} (${location.city})</li>`;
                });
                locationsHTML += '</ul>';
            }
        } catch (e) {
            console.log('No locations found');
        }

        const content = document.getElementById('partnerDetailsContent');
        content.innerHTML = `
            <h2>${partner.name}</h2>
            <span class="badge" style="margin-bottom:1rem;">${partner.type || 'Partner'}</span>
            
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:2rem;margin:2rem 0;">
                <div>
                    <h3>Partner Information</h3>
                    <div class="card-field">
                        <span class="card-label">Type:</span>
                        <span class="card-value">${partner.type || 'N/A'}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Description:</span>
                        <span class="card-value">${partner.description || 'N/A'}</span>
                    </div>
                    <div class="card-field">
                        <span class="card-label">Status:</span>
                        <span class="card-value status-${partner.is_active ? 'active' : 'inactive'}">
                            ${partner.is_active ? 'Active' : 'Inactive'}
                        </span>
                    </div>
                </div>
                <div>
                    <h3>Contact Information</h3>
                    ${contactsHTML}
                </div>
            </div>
            
            <div style="margin:2rem 0;">
                <h3>Locations</h3>
                ${locationsHTML}
            </div>
            
            <div style="display:flex;gap:1rem;justify-content:flex-end;">
                <button class="btn" onclick="closePartnerDetailsModal();">Close</button>
            </div>
        `;

        document.getElementById('partnerDetailsModal').style.display = 'flex';
    } catch (error) {
        showAlert(error.message, 'error');
    }
}

// Offer Redemption
function redeemOfferClick(offerId) {
    if (!currentUser) {
        showAlert('Please log in to redeem offers', 'warning');
        showLoginModal();
        return;
    }
    redeemOfferModal(offerId);
}

function redeemOfferModal(offerId) {
    const modal = document.getElementById('offerDetailsModal');
    const offerTitle = modal.querySelector('h2')?.textContent || 'Offer';

    const confirmRedemption = confirm(
        `Are you sure you want to redeem "${offerTitle}"?\n\nThis offer will be added to your redemptions.`
    );

    if (confirmRedemption) {
        redeemOffer(offerId);
    }
}

async function redeemOffer(offerId) {
    try {
        await api.redeemOffer(offerId, {});
        showAlert('Offer redeemed successfully! Check your dashboard for details.', 'success');
        closeOfferDetailsModal();
        if (currentUser) {
            loadUserRedemptions();
        }
    } catch (error) {
        showAlert(error.message, 'error');
    }
}

// Filter Functions
function populateCategoryFilter() {
    const select = document.getElementById('categoryFilter');
    select.innerHTML = '<option value="">All Categories</option>';

    allCategories.forEach((category) => {
        const option = document.createElement('option');
        option.value = category.id;
        option.textContent = category.category_name;
        select.appendChild(option);
    });
}

function filterOffers() {
    const searchTerm = document.getElementById('searchOffers').value.toLowerCase();
    const categoryId = document.getElementById('categoryFilter').value;

    let filtered = allOffers.filter((offer) => {
        const matchesSearch =
            offer.offer_title.toLowerCase().includes(searchTerm) ||
            (offer.offer_description && offer.offer_description.toLowerCase().includes(searchTerm));
        const matchesCategory = !categoryId || offer.category_id == categoryId;
        return matchesSearch && matchesCategory;
    });

    renderOffers(filtered);
}

function filterPartners() {
    const searchTerm = document.getElementById('searchPartners').value.toLowerCase();

    let filtered = allPartners.filter(
        (partner) =>
            partner.company_name.toLowerCase().includes(searchTerm) ||
            (partner.business_details && partner.business_details.toLowerCase().includes(searchTerm))
    );

    renderPartners(filtered);
}

// Utility Functions
function getCategoryName(categoryId) {
    const category = allCategories.find((c) => c.id === categoryId);
    return category ? category.name : 'Unknown';
}

function showAlert(message, type = 'success') {
    const alertContainer = document.getElementById('alertContainer');
    const alert = document.createElement('div');
    alert.className = `alert alert-${type}`;
    alert.textContent = message;

    alertContainer.appendChild(alert);

    // Auto-remove after 4 seconds
    setTimeout(() => {
        alert.remove();
    }, 4000);
}
// Carousel Functions
let currentCarouselSlide = 1;

function changeSlide(n) {
    showSlide(currentCarouselSlide += n);
}

function currentSlide(n) {
    showSlide(currentCarouselSlide = n);
}

function showSlide(n) {
    const slides = document.getElementsByClassName('carousel-slide');
    const dots = document.getElementsByClassName('carousel-dot');
    
    if (n > slides.length) {
        currentCarouselSlide = 1;
    }
    if (n < 1) {
        currentCarouselSlide = slides.length;
    }
    
    for (let i = 0; i < slides.length; i++) {
        slides[i].classList.remove('active');
    }
    for (let i = 0; i < dots.length; i++) {
        dots[i].classList.remove('active');
    }
    
    if (slides[currentCarouselSlide - 1]) {
        slides[currentCarouselSlide - 1].classList.add('active');
    }
    if (dots[currentCarouselSlide - 1]) {
        dots[currentCarouselSlide - 1].classList.add('active');
    }
}

// Auto-rotate carousel
setInterval(() => {
    changeSlide(1);
}, 5000);

// Populate Category Showcase
function populateCategoryShowcase() {
    const showcase = document.getElementById('categoriesShowcase');
    if (!showcase || !allCategories || allCategories.length === 0) return;
    
    let html = '';
    const categoryEmojis = {
        'Electricity Conservation': '⚡',
        'Water Conservation': '💧',
        'Renewable Energy': '☀️',
        'Smart Metering': '📊',
        'Home Services': '🏠'
    };
    
    const categoryDescriptions = {
        'Electricity Conservation': 'Save on electricity bills with smart solutions',
        'Water Conservation': 'Reduce water usage with efficient systems',
        'Renewable Energy': 'Go green with solar and eco-friendly options',
        'Smart Metering': 'Monitor and control usage in real-time',
        'Home Services': 'Home efficiency and maintenance services'
    };
    
    allCategories.forEach((category, index) => {
        const emoji = categoryEmojis[category.category_name] || '✨';
        const description = categoryDescriptions[category.category_name] || category.category_description;
        const offerCount = allOffers.filter(o => o.category_id === category.id).length;
        
        html += `
            <div class="category-card" onclick="filterByCategoryFromShowcase(${category.id})">
                <div class="category-card-image" style="font-size: 3rem; display: flex; align-items: center; justify-content: center; background: linear-gradient(135deg, #1b7a3f 0%, #2ba84e 100%);">
                    ${emoji}
                </div>
                <div class="category-card-content">
                    <div>
                        <div class="category-card-title">${category.category_name}</div>
                        <div class="category-card-description">${description}</div>
                    </div>
                    <div class="category-card-count">${offerCount} Offer${offerCount !== 1 ? 's' : ''}</div>
                </div>
            </div>
        `;
    });
    
    showcase.innerHTML = html;
}

function filterByCategoryFromShowcase(categoryId) {
    const categoryFilter = document.getElementById('categoryFilter');
    if (categoryFilter) {
        categoryFilter.value = categoryId;
        showOffers();
        filterOffers();
    }
}

// Update populateCategoryFilter to also call populateCategoryShowcase
const originalPopulateCategoryFilter = populateCategoryFilter;
function populateCategoryFilter() {
    originalPopulateCategoryFilter.call(this);
    populateCategoryShowcase();
}

// Dashboard Functions
async function loadDashboardStats() {
    try {
        const offersCount = allOffers.length;
        const partnersCount = allPartners.length;
        
        document.getElementById('totalOffersCount').textContent = offersCount;
        document.getElementById('totalPartnersCount').textContent = partnersCount;
        
        // Calculate total savings (average discount * number of offers)
        const avgDiscount = allOffers.reduce((sum, offer) => sum + (offer.discount_percentage || 0), 0) / Math.max(offersCount, 1);
        const estimatedSavings = Math.round(avgDiscount * 50); // Assume 50 AED per offer
        document.getElementById('totalSavingsAmount').textContent = `AED ${estimatedSavings}`;
        
        // My redemptions count
        if (currentUser) {
            try {
                const redemptions = await api.getUserRedemptions();
                document.getElementById('myRedemptionsCount').textContent = (redemptions && redemptions.length) || '0';
            } catch (e) {
                document.getElementById('myRedemptionsCount').textContent = '0';
            }
        } else {
            document.getElementById('myRedemptionsCount').textContent = '0';
        }
    } catch (error) {
        console.error('Error loading dashboard stats:', error);
    }
}

async function loadRecentOffers() {
    try {
        const recentOffers = allOffers.slice(0, 5).sort((a, b) => new Date(b.start_date) - new Date(a.start_date));
        let html = '<ul>';
        
        recentOffers.forEach(offer => {
            const discount = offer.discount_percentage || 0;
            const status = offer.status || 'ACTIVE';
            html += `
                <li style="display: flex; justify-content: space-between; align-items: center; padding: 0.75rem 0; border-bottom: 1px solid #e0e0e0;">
                    <div>
                        <strong>${offer.offer_title}</strong>
                        <span style="font-size: 0.85rem; color: #666; margin-left: 0.5rem;">(${getCategoryName(offer.category_id)})</span>
                    </div>
                    <span style="background-color: #4dc66d; color: white; padding: 0.25rem 0.75rem; border-radius: 4px; font-weight: bold;">${discount}% OFF</span>
                </li>
            `;
        });
        
        html += '</ul>';
        if (recentOffers.length === 0) html = '<p style="text-align: center; color: #666;">No offers available</p>';
        
        document.getElementById('recentOffersList').innerHTML = html;
    } catch (error) {
        console.error('Error loading recent offers:', error);
    }
}

async function loadFeaturedPartners() {
    try {
        const featuredPartners = allPartners.slice(0, 5).filter(p => p.is_active);
        let html = '<ul>';
        
        featuredPartners.forEach(partner => {
            const offerCount = allOffers.filter(o => o.partner_id === partner.id).length;
            html += `
                <li style="display: flex; justify-content: space-between; align-items: center; padding: 0.75rem 0; border-bottom: 1px solid #e0e0e0;">
                    <div>
                        <strong>${partner.company_name}</strong>
                        <span style="font-size: 0.85rem; color: #666; margin-left: 0.5rem;">${partner.business_type || 'Partner'}</span>
                    </div>
                    <span style="background-color: #2ba84e; color: white; padding: 0.25rem 0.75rem; border-radius: 4px; font-size: 0.85rem;">${offerCount} offers</span>
                </li>
            `;
        });
        
        html += '</ul>';
        if (featuredPartners.length === 0) html = '<p style="text-align: center; color: #666;">No partners available</p>';
        
        document.getElementById('featuredPartnersList').innerHTML = html;
    } catch (error) {
        console.error('Error loading featured partners:', error);
    }
}

async function loadCategoryBreakdown() {
    try {
        let html = '<div class="category-stats">';
        
        allCategories.forEach(category => {
            const offersInCategory = allOffers.filter(o => o.category_id === category.id).length;
            html += `
                <div class="category-stat-item">
                    <div class="category-stat-name">${category.category_name}</div>
                    <div class="category-stat-count">${offersInCategory}</div>
                </div>
            `;
        });
        
        html += '</div>';
        document.getElementById('categoryBreakdown').innerHTML = html;
    } catch (error) {
        console.error('Error loading category breakdown:', error);
    }
}