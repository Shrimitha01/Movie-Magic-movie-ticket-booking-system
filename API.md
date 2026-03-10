# API Documentation - Movie Magic

## Base URL

```
Development: http://localhost:5000
Production: https://your-domain.com
```

## Authentication

All protected endpoints require an authenticated session. Use `/auth/login` to authenticate.

## Endpoints

### Authentication Routes (`/auth`)

#### POST /auth/register
Register a new user

**Request:**
```json
{
  "email": "user@example.com",
  "username": "johndoe",
  "full_name": "John Doe",
  "password": "password123",
  "confirm_password": "password123"
}
```

**Response (Success):**
```json
{
  "success": true,
  "message": "Registration successful! Please login."
}
```

---

#### POST /auth/login
Authenticate user

**Request:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response (Success):**
```json
{
  "success": true,
  "message": "Welcome back, johndoe!"
}
```

---

#### GET /auth/logout
Logout current user

**Response:**
```json
{
  "success": true,
  "message": "You have been logged out"
}
```

---

#### GET /auth/profile
Get user profile (requires authentication)

**Response:**
```json
{
  "UserID": "USER#uuid",
  "Email": "user@example.com",
  "Username": "johndoe",
  "FullName": "John Doe",
  "Phone": "",
  "Address": "",
  "City": "",
  "State": "",
  "ZipCode": ""
}
```

---

#### POST /auth/profile/update
Update user profile (requires authentication)

**Request:**
```json
{
  "phone": "(555) 123-4567",
  "address": "123 Main St",
  "city": "New York",
  "state": "NY",
  "zipcode": "10001"
}
```

---

### Movie Routes (`/movies`)

#### GET /movies/browse
Get all active movies

**Response:**
```json
{
  "movies": [
    {
      "MovieID": "MOVIE#uuid",
      "Title": "The Last Action Hero",
      "Description": "A thrilling action movie",
      "Genre": "Action",
      "Duration": 130,
      "Rating": "8.5",
      "ReleaseDate": "2026-03-01",
      "PosterURL": "https://...",
      "CreatedAt": "2026-03-09T10:00:00"
    }
  ]
}
```

---

#### GET /movies/search?q=query
Search movies by title or genre

**Parameters:**
- `q` (string): Search query (minimum 2 characters)

**Response:**
```json
{
  "status": "success",
  "movies": [...],
  "count": 5
}
```

---

#### GET /movies/<movie_id>
Get movie details

**Response:**
```json
{
  "MovieID": "MOVIE#uuid",
  "Title": "Movie Title",
  "Description": "Description",
  "Genre": "Action",
  "Duration": 130,
  "Rating": "8.5",
  "ReleaseDate": "2026-03-01",
  "PosterURL": "https://...",
  "CreatedAt": "2026-03-09T10:00:00",
  "IsActive": true
}
```

---

#### GET /movies/by-location/<city>
Get movies available in a specific city

**Response:**
```json
{
  "movies": [...],
  "theaters": [...],
  "city": "New York"
}
```

---

#### GET /movies/api/by-city/<city>
API endpoint for movies by city (JSON response)

**Response:**
```json
{
  "status": "success",
  "city": "New York",
  "theaters": [...],
  "movies": [...]
}
```

---

#### GET /movies/trending
Get trending movies

**Response:**
```json
{
  "movies": [
    {
      "MovieID": "MOVIE#uuid",
      "Title": "Popular Movie",
      "Rating": "8.9",
      ...
    }
  ]
}
```

---

### Booking Routes (`/bookings`)

#### GET /bookings/<movie_id>/select-seats
Show seat selection page (requires authentication)

---

#### POST /bookings/<movie_id>/summary
Booking summary (requires authentication)

**Request:**
```json
{
  "theater_id": "THEATER#1",
  "show_time": "5:00 PM",
  "seats": "A1,A2,A3"
}
```

---

#### GET /bookings/<booking_id>/confirmation
Get booking confirmation (requires authentication)

**Response:**
```json
{
  "booking": {
    "BookingID": "BOOKING#uuid",
    "UserID": "USER#uuid",
    "MovieID": "MOVIE#uuid",
    "TheaterID": "THEATER#1",
    "ShowTime": "5:00 PM",
    "Seats": ["A1", "A2", "A3"],
    "TotalPrice": 37.50,
    "Status": "CONFIRMED",
    "CreatedAt": "2026-03-09T10:30:00"
  }
}
```

---

#### GET /bookings/history
Get user booking history (requires authentication)

**Response:**
```json
{
  "bookings": [
    {
      "BookingID": "BOOKING#uuid",
      "MovieTitle": "Movie Name",
      "ShowTime": "5:00 PM",
      "Seats": ["A1", "A2"],
      "TotalPrice": 25.00,
      "Status": "CONFIRMED",
      "CreatedAt": "2026-03-09T10:30:00",
      "PosterURL": "https://..."
    }
  ]
}
```

---

#### GET /bookings/api/check-seat-availability/<movie_id>
Check available seats for a movie

**Response:**
```json
{
  "status": "success",
  "available_seats": ["A1", "A2", "A3", ...],
  "total_seats": 100
}
```

---

#### POST /bookings/api/cancel/<booking_id>
Cancel a booking (requires authentication)

**Response:**
```json
{
  "status": "success",
  "message": "Booking cancelled"
}
```

---

### Main Routes (`/`)

#### GET /
Home page

---

#### GET /dashboard
User dashboard (requires authentication)

---

#### GET /about
About page

---

#### GET /contact
Contact page

---

## Error Responses

### 400 Bad Request
```json
{
  "status": "error",
  "message": "Invalid request"
}
```

### 401 Unauthorized
```json
{
  "status": "error",
  "message": "Authentication required"
}
```

### 404 Not Found
```json
{
  "status": "error",
  "message": "Resource not found"
}
```

### 500 Internal Server Error
```json
{
  "status": "error",
  "message": "An error occurred"
}
```

---

## Rate Limiting

(Future implementation)
- 100 requests per minute for authenticated users
- 20 requests per minute for anonymous users

---

## Pagination

Movies endpoint supports pagination:

```
GET /movies/browse?page=1&per_page=10
```

---

## Data Types

| Type | Format | Example |
|------|--------|---------|
| ID | UUID | USER#550e8400-e29b-41d4-a716-446655440000 |
| Email | RFC 5322 | user@example.com |
| DateTime | ISO 8601 | 2026-03-09T10:30:00.000Z |
| Price | Decimal | 25.50 |
| Duration | Integer | 130 |

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

---

## Examples

### Complete Booking Flow

1. **Login**
```
POST /auth/login
→ Session established
```

2. **Browse Movies**
```
GET /movies/browse
→ Get list of available movies
```

3. **View Movie Details**
```
GET /movies/{movie_id}
→ Get movie information
```

4. **Select Seats**
```
GET /bookings/{movie_id}/select-seats
→ Show seat selection interface
```

5. **Create Booking**
```
POST /bookings/{movie_id}/summary
{
  "theater_id": "THEATER#1",
  "show_time": "5:00 PM",
  "seats": "A1,A2,A3"
}
→ Booking confirmed
```

6. **View Confirmation**
```
GET /bookings/{booking_id}/confirmation
→ Display booking details
```

7. **Check History**
```
GET /bookings/history
→ View all user bookings
```

---

## Webhooks

(Future implementation)

Webhooks for:
- Booking confirmation
- Cancellation confirmation
- Payment updates

---

## Support

For API issues:
- Email: api-support@moviemagic.com
- GitHub Issues: [Submit Issue]
- Documentation: [Wiki]
