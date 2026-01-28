// API Client for DEWA Store
class APIClient {
    constructor(baseURL = 'http://127.0.0.1:8080') {
        this.baseURL = baseURL;
    }

    // Set token after login
    setToken(token) {
        localStorage.setItem('token', token);
    }

    // Clear token on logout
    clearToken() {
        localStorage.removeItem('token');
    }

    // Build headers with authentication
    getHeaders() {
        const headers = {
            'Content-Type': 'application/json',
        };
        const token = localStorage.getItem('token');
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }
        return headers;
    }

    // Make API request
    async request(endpoint, options = {}) {
        const url = `${this.baseURL}${endpoint}`;
        const headers = this.getHeaders();
        
        try {
            const response = await fetch(url, {
                ...options,
                headers: headers,
            });

            const data = await response.json();
            
            if (response.status === 401) {
                this.clearToken();
                window.location.reload();
            }

            if (!response.ok) {
                const errorMessage = data.message || data.error || `HTTP ${response.status}`;
                console.error(`API Error [${response.status}]:`, url, errorMessage, data);
                throw new Error(errorMessage);
            }

            return data;
        } catch (error) {
            console.error('Fetch error:', error);
            throw error;
        }
    }

    // AUTH ENDPOINTS
    async register(userData) {
        return this.request('/api/v1/auth/register', {
            method: 'POST',
            body: JSON.stringify(userData),
        });
    }

    async login(email, password) {
        return this.request('/api/v1/auth/login', {
            method: 'POST',
            body: JSON.stringify({ email, password }),
        });
    }

    // USER ENDPOINTS
    async getProfile() {
        return this.request('/api/v1/users/profile');
    }

    async updateProfile(userData) {
        return this.request('/api/v1/users/profile', {
            method: 'PUT',
            body: JSON.stringify(userData),
        });
    }

    async getAllUsers() {
        return this.request('/api/v1/users');
    }

    async getUserById(id) {
        return this.request(`/api/v1/users/${id}`);
    }

    // OFFER ENDPOINTS
    async getAllOffers() {
        const response = await this.request('/api/v1/offers');
        return response.data || [];
    }

    async getOfferById(id) {
        return this.request(`/api/v1/offers/${id}`);
    }

    async createOffer(offerData) {
        return this.request('/api/v1/offers', {
            method: 'POST',
            body: JSON.stringify(offerData),
        });
    }

    async updateOffer(id, offerData) {
        return this.request(`/api/v1/offers/${id}`, {
            method: 'PUT',
            body: JSON.stringify(offerData),
        });
    }

    async deleteOffer(id) {
        return this.request(`/api/v1/offers/${id}`, {
            method: 'DELETE',
        });
    }

    async getOffersByCategory(categoryId) {
        return this.request(`/api/v1/offers/category/${categoryId}`);
    }

    async redeemOffer(offerId, redemptionData) {
        return this.request(`/api/v1/offers/${offerId}/redeem`, {
            method: 'POST',
            body: JSON.stringify(redemptionData),
        });
    }

    // PARTNER ENDPOINTS
    async getAllPartners() {
        const response = await this.request('/api/v1/partners');
        return response.data || [];
    }

    async getPartnerById(id) {
        return this.request(`/api/v1/partners/${id}`);
    }

    async createPartner(partnerData) {
        return this.request('/api/v1/partners', {
            method: 'POST',
            body: JSON.stringify(partnerData),
        });
    }

    async updatePartner(id, partnerData) {
        return this.request(`/api/v1/partners/${id}`, {
            method: 'PUT',
            body: JSON.stringify(partnerData),
        });
    }

    async deletePartner(id) {
        return this.request(`/api/v1/partners/${id}`, {
            method: 'DELETE',
        });
    }

    async getPartnerContacts(partnerId) {
        return this.request(`/api/v1/partners/${partnerId}/contacts`);
    }

    async getPartnerLocations(partnerId) {
        return this.request(`/api/v1/partners/${partnerId}/locations`);
    }

    async addPartnerContact(partnerId, contactData) {
        return this.request(`/api/v1/partners/${partnerId}/contacts`, {
            method: 'POST',
            body: JSON.stringify(contactData),
        });
    }

    async addPartnerLocation(partnerId, locationData) {
        return this.request(`/api/v1/partners/${partnerId}/locations`, {
            method: 'POST',
            body: JSON.stringify(locationData),
        });
    }

    // CATEGORY ENDPOINTS
    async getAllCategories() {
        const response = await this.request('/api/v1/categories');
        return response.data || [];
    }

    // REDEMPTION ENDPOINTS
    async getUserRedemptions() {
        // Since we have JWT, we need to get user_id from response first
        // This is a workaround - ideally backend should have /users/me/redemptions endpoint
        try {
            const user = await this.getProfile();
            return this.request(`/api/v1/users/${user.id}/redemptions`);
        } catch (error) {
            console.error('Error fetching user redemptions:', error);
            return [];
        }
    }

    async getAllRedemptions() {
        return this.request('/api/v1/redemptions');
    }

    async approveRedemption(redemptionId) {
        return this.request(`/api/v1/redemptions/${redemptionId}/approve`, {
            method: 'PUT',
        });
    }

    async rejectRedemption(redemptionId) {
        return this.request(`/api/v1/redemptions/${redemptionId}/reject`, {
            method: 'PUT',
        });
    }

    // HEALTH CHECK
    async healthCheck() {
        try {
            const response = await fetch(`${this.baseURL}/health`);
            return response.ok;
        } catch (error) {
            return false;
        }
    }
}

// Initialize API client
const api = new APIClient();
