#!/usr/bin/env python
"""
Movie Magic - Main Application Entry Point
Runs the Flask development or production server
"""

import os
from dotenv import load_dotenv
from app import create_app
from app.models import (
    init_dynamodb, User, Movie, Theater, Booking
)

# Load environment variables
load_dotenv()

# Create Flask application
app = create_app()

# Command-line interface
@app.shell_context_processor
def make_shell_context():
    return {
        'app': app,
        'db': init_dynamodb,
        'User': User,
        'Movie': Movie,
        'Theater': Theater,
        'Booking': Booking
    }

@app.cli.command()
def init_db():
    """Initialize DynamoDB tables"""
    print("Initializing DynamoDB...")
    try:
        init_dynamodb()
        print("✓ DynamoDB initialized successfully")
    except Exception as e:
        print(f"✗ Error initializing DynamoDB: {e}")

@app.cli.command()
def seed_data():
    """Seed comprehensive sample data to DynamoDB (BookMyShow style)"""
    print("Seeding comprehensive movie database...")
    try:
        # MOVIES - Similar to BookMyShow catalog
        movies_data = [
            # Action/Thriller
            {
                'title': 'Dune: Awakening',
                'description': 'An epic sci-fi action thriller set on a desert planet',
                'genre': 'Action',
                'duration': 165,
                'rating': '9.2',
                'release_date': '2026-03-01',
                'poster_url': 'https://via.placeholder.com/300x450?text=Dune'
            },
            {
                'title': 'Midnight Chase',
                'description': 'High-octane action with international espionage',
                'genre': 'Action',
                'duration': 128,
                'rating': '8.6',
                'release_date': '2026-03-05',
                'poster_url': 'https://via.placeholder.com/300x450?text=Midnight+Chase'
            },
            {
                'title': 'Thunderstrike',
                'description': 'An intense action-packed thriller with stunning visuals',
                'genre': 'Action',
                'duration': 142,
                'rating': '8.4',
                'release_date': '2026-03-08',
                'poster_url': 'https://via.placeholder.com/300x450?text=Thunderstrike'
            },
            # Comedy
            {
                'title': 'Office Chaos',
                'description': 'A hilarious comedy about workplace mishaps',
                'genre': 'Comedy',
                'duration': 105,
                'rating': '8.1',
                'release_date': '2026-03-02',
                'poster_url': 'https://via.placeholder.com/300x450?text=Office+Chaos'
            },
            {
                'title': 'Love at First Laugh',
                'description': 'Romantic comedy set in a small coastal town',
                'genre': 'Comedy',
                'duration': 98,
                'rating': '7.9',
                'release_date': '2026-03-10',
                'poster_url': 'https://via.placeholder.com/300x450?text=Love+Laugh'
            },
            # Drama
            {
                'title': 'The Last Letter',
                'description': 'A touching drama about family reunion and forgiveness',
                'genre': 'Drama',
                'duration': 132,
                'rating': '8.7',
                'release_date': '2026-03-03',
                'poster_url': 'https://via.placeholder.com/300x450?text=Last+Letter'
            },
            {
                'title': 'Echoes of Tomorrow',
                'description': 'A powerful drama exploring human connections',
                'genre': 'Drama',
                'duration': 128,
                'rating': '8.5',
                'release_date': '2026-03-12',
                'poster_url': 'https://via.placeholder.com/300x450?text=Echoes'
            },
            # Sci-Fi
            {
                'title': 'Space: The Final Frontier',
                'description': 'An epic sci-fi adventure to the edge of the universe',
                'genre': 'Sci-Fi',
                'duration': 158,
                'rating': '9.1',
                'release_date': '2026-03-04',
                'poster_url': 'https://via.placeholder.com/300x450?text=Space'
            },
            {
                'title': 'Cyber Nexus',
                'description': 'A mind-bending sci-fi thriller in a digital world',
                'genre': 'Sci-Fi',
                'duration': 145,
                'rating': '8.8',
                'release_date': '2026-03-15',
                'poster_url': 'https://via.placeholder.com/300x450?text=Cyber+Nexus'
            },
            # Horror
            {
                'title': 'The Midnight Hour',
                'description': 'A spine-chilling horror film with supernatural twists',
                'genre': 'Horror',
                'duration': 112,
                'rating': '7.8',
                'release_date': '2026-03-06',
                'poster_url': 'https://via.placeholder.com/300x450?text=Midnight'
            },
            {
                'title': 'Shadows of Fear',
                'description': 'Terrifying supernatural horror experience',
                'genre': 'Horror',
                'duration': 108,
                'rating': '7.6',
                'release_date': '2026-03-18',
                'poster_url': 'https://via.placeholder.com/300x450?text=Shadows'
            },
            # Animation
            {
                'title': 'Beyond the Stars',
                'description': 'An animated adventure for the whole family',
                'genre': 'Animation',
                'duration': 92,
                'rating': '8.3',
                'release_date': '2026-03-07',
                'poster_url': 'https://via.placeholder.com/300x450?text=Beyond+Stars'
            },
            # Romance
            {
                'title': 'Under the Moonlight',
                'description': 'A beautiful romantic drama with stunning cinematography',
                'genre': 'Romance',
                'duration': 135,
                'rating': '8.4',
                'release_date': '2026-03-09',
                'poster_url': 'https://via.placeholder.com/300x450?text=Moonlight'
            }
        ]

        print("\n📽️  CREATING MOVIES:")
        for movie in movies_data:
            result = Movie.create_movie(**movie)
            if result['success']:
                print(f"   ✓ {movie['title']} ({movie['genre']})")
            else:
                print(f"   ✗ Failed: {movie['title']}")

        # THEATERS - Multiple cities with multiple screens
        theaters_data = [
            # New York - 5 theaters
            {
                'name': 'PVR Cinemas - Times Square',
                'city': 'New York',
                'state': 'NY',
                'capacity': 500,
                'address': '123 Times Square'
            },
            {
                'name': 'IMAX Theater - Midtown',
                'city': 'New York',
                'state': 'NY',
                'capacity': 450,
                'address': '456 Midtown Ave'
            },
            {
                'name': 'Regal Cinemas - Downtown',
                'city': 'New York',
                'state': 'NY',
                'capacity': 380,
                'address': '789 Downtown St'
            },
            {
                'name': 'AMC Premier - Broadway',
                'city': 'New York',
                'state': 'NY',
                'capacity': 520,
                'address': '321 Broadway'
            },
            {
                'name': 'Cineplex - Upper West Side',
                'city': 'New York',
                'state': 'NY',
                'capacity': 320,
                'address': '654 Upper West'
            },
            # Los Angeles - 5 theaters
            {
                'name': 'ArcLight Cinerama',
                'city': 'Los Angeles',
                'state': 'CA',
                'capacity': 480,
                'address': '123 Hollywood Blvd'
            },
            {
                'name': 'Alamo Drafthouse - Downtown LA',
                'city': 'Los Angeles',
                'state': 'CA',
                'capacity': 350,
                'address': '456 Downtown LA'
            },
            {
                'name': 'AMC Burbank 16',
                'city': 'Los Angeles',
                'state': 'CA',
                'capacity': 420,
                'address': '789 Burbank'
            },
            {
                'name': 'Regal LA Live',
                'city': 'Los Angeles',
                'state': 'CA',
                'capacity': 390,
                'address': '321 LA Live'
            },
            {
                'name': 'Cinemark Beverly Hills',
                'city': 'Los Angeles',
                'state': 'CA',
                'capacity': 340,
                'address': '654 Beverly Hills'
            },
            # Chicago - 4 theaters
            {
                'name': 'Alamo Drafthouse - Chicago',
                'city': 'Chicago',
                'state': 'IL',
                'capacity': 400,
                'address': '111 Michigan Ave'
            },
            {
                'name': 'AMC River East 21',
                'city': 'Chicago',
                'state': 'IL',
                'capacity': 460,
                'address': '222 River East'
            },
            {
                'name': 'Regal Chicago Downtown',
                'city': 'Chicago',
                'state': 'IL',
                'capacity': 380,
                'address': '333 Downtown'
            },
            {
                'name': 'Cinemark Lincoln Park',
                'city': 'Chicago',
                'state': 'IL',
                'capacity': 320,
                'address': '444 Lincoln Park'
            },
            # San Francisco - 3 theaters
            {
                'name': 'Alamo Drafthouse - San Francisco',
                'city': 'San Francisco',
                'state': 'CA',
                'capacity': 380,
                'address': '555 Market St'
            },
            {
                'name': 'AMC Van Ness 14',
                'city': 'San Francisco',
                'state': 'CA',
                'capacity': 410,
                'address': '666 Van Ness'
            },
            {
                'name': 'Cinemark SF Marina',
                'city': 'San Francisco',
                'state': 'CA',
                'capacity': 330,
                'address': '777 Marina'
            }
        ]

        print("\n🎭  CREATING THEATERS:")
        for theater in theaters_data:
            result = Theater.create_theater(**theater)
            if result['success']:
                print(f"   ✓ {theater['name']} - {theater['city']}")
            else:
                print(f"   ✗ Failed: {theater['name']}")

        print("\n✅ DATABASE SEEDED SUCCESSFULLY!")
        print(f"   • {len(movies_data)} movies created")
        print(f"   • {len(theaters_data)} theaters created")
        print(f"   • Ready to book tickets!\n")
    except Exception as e:
        print(f"✗ Error seeding data: {e}")

if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000)),
        debug=os.environ.get('FLASK_ENV') == 'development'
    )
