"""
Service layer for AI-powered game generation
"""
import json
import random
from django.core.files.base import ContentFile
from .utils import query_text_generation, query_image_generation
from .models import Game, Character, Location


def generate_universe(genre, ambiance, keywords, references=""):
    """Generate game universe description"""
    
    # Direct instruction for Flan-T5
    prompt = f"Write a short description of a {genre} video game universe with a {ambiance} atmosphere featuring {keywords}:"
    
    result = query_text_generation(prompt, max_tokens=80)
    
    return result if result else f"A mysterious {ambiance} {genre} universe featuring {keywords} awaits discovery."


def generate_story(genre, ambiance, keywords, universe_text):
    """Generate 3-act story structure"""
    
    # Generate each act with clear instructions for Flan-T5
    prompt1 = f"Write act 1 of a {genre} game story. The hero begins their journey:"
    act1 = query_text_generation(prompt1, max_tokens=60)
    
    prompt2 = f"Write act 2 of a {genre} game story. A shocking plot twist occurs:"
    act2 = query_text_generation(prompt2, max_tokens=60)
    
    prompt3 = f"Write act 3 of a {genre} game story. The final confrontation:"
    act3 = query_text_generation(prompt3, max_tokens=60)
    
    # Return the three acts with fallbacks
    acts = {
        "act1": act1 if act1 else "The hero awakens to discover their destiny and embarks on an epic quest.",
        "act2": act2 if act2 else "A shocking betrayal reveals the true enemy, forcing the hero to make a difficult choice.",
        "act3": act3 if act3 else "The hero must face their greatest challenge and save the world from destruction."
    }
    
    return acts


def generate_characters(genre, ambiance, keywords, universe_text, num_characters=3):
    """Generate game characters with Flan-T5"""
    
    character_roles = ["Protagonist", "Ally", "Mentor"]
    
    characters_data = []
    
    for i in range(min(num_characters, 3)):
        # Generate character name based on genre and ambiance
        name_prompt = f"Create a name for a {character_roles[i].lower()} character in a {ambiance} {genre} game:"
        character_name = query_text_generation(name_prompt, max_tokens=10)
        if not character_name or len(character_name) > 30:
            character_name = ["Hero", "Ally", "Mentor"][i]
        
        # Generate character class
        class_prompt = f"What class is {character_name} in a {genre} game? (one word)"
        character_class = query_text_generation(class_prompt, max_tokens=10)
        if not character_class or len(character_class) > 20:
            character_class = ["Warrior", "Mage", "Rogue"][i]
        
        # Generate character background
        background_prompt = f"Write a short background for {character_name}, a {character_class} in a {genre} game:"
        background = query_text_generation(background_prompt, max_tokens=50)
        
        char_data = {
            'name': character_name.strip(),
            'class_type': character_class.strip(),
            'role': character_roles[i],
            'background': background if background else f"A skilled {character_class.lower()} with a mysterious past.",
            'gameplay_description': f"Master of {character_class.lower()} abilities and combat techniques."
        }
        characters_data.append(char_data)
    
    return characters_data


def generate_locations(genre, ambiance, keywords, universe_text, num_locations=4):
    """Generate game locations with Flan-T5"""
    
    locations_data = []
    
    for i in range(min(num_locations, 3)):
        # Generate location name based on genre and ambiance
        name_prompt = f"Create a name for a location in a {ambiance} {genre} game:"
        location_name = query_text_generation(name_prompt, max_tokens=15)
        if not location_name or len(location_name) > 50:
            location_name = ["The Starting Zone", "The Mysterious Place", "The Final Destination"][i]
        
        # Generate location description
        desc_prompt = f"Describe {location_name} in a {genre} game with {ambiance} atmosphere:"
        desc = query_text_generation(desc_prompt, max_tokens=60)
        
        loc_data = {
            'name': location_name.strip(),
            'description': desc if desc else f"A mysterious location filled with secrets and danger."
        }
        locations_data.append(loc_data)
    
    return locations_data


def generate_presentation(game_data):
    """Generate game presentation/pitch deck"""
    
    prompt = f"Write a short pitch for a {game_data['genre']} game called {game_data['title']} with {game_data['ambiance']} atmosphere:"
    result = query_text_generation(prompt, max_tokens=80)
    
    return result if result else f"{game_data['title']} is an exciting {game_data['genre']} game that combines stunning visuals with compelling gameplay."


def generate_character_image(character_data, game_ambiance):
    """Generate character concept art"""
    
    prompt = f"highly detailed concept art of {character_data['name']}, a {character_data['class_type']}, {game_ambiance} style, professional game character design, artstation quality, detailed, cinematic lighting"
    
    image = query_image_generation(prompt)
    return image


def generate_environment_image(location_data, game_ambiance):
    """Generate environment concept art"""
    
    prompt = f"highly detailed concept art of {location_data['name']}, {game_ambiance} environment, professional game environment design, artstation quality, atmospheric, cinematic, epic scale"
    
    image = query_image_generation(prompt)
    return image


def create_complete_game(user, form_data=None, explore_mode=False):
    """
    Main function to generate a complete game concept
    
    Args:
        user: Django User object
        form_data: Dictionary with genre, ambiance, keywords, references
        explore_mode: If True, generate random values
    
    Returns:
        Game object
    """
    
    if explore_mode or not form_data:
        # Random generation for explore mode
        from .models import Game
        genres = [choice[0] for choice in Game.GENRE_CHOICES]
        ambiances = [choice[0] for choice in Game.AMBIANCE_CHOICES]
        
        keywords_options = [
            "time loop, destiny, sacrifice",
            "AI rebellion, consciousness, freedom",
            "ancient prophecy, chosen one, redemption",
            "parallel dimensions, identity, choice",
            "memory loss, truth, awakening"
        ]
        
        form_data = {
            'genre': random.choice(genres),
            'ambiance': random.choice(ambiances),
            'keywords': random.choice(keywords_options),
            'references': ''
        }
    else:
        # Provide defaults if manual form is partially empty
        from .models import Game
        keywords_options = [
            "time loop, destiny, sacrifice",
            "AI rebellion, consciousness, freedom",
            "ancient prophecy, chosen one, redemption",
            "parallel dimensions, identity, choice",
            "memory loss, truth, awakening"
        ]
        if not form_data.get('keywords') or not form_data['keywords'].strip():
            form_data['keywords'] = random.choice(keywords_options)
    
    # Step 1: Generate universe
    universe_text = generate_universe(
        form_data['genre'],
        form_data['ambiance'],
        form_data['keywords'],
        form_data.get('references', '')
    )
    
    # Step 2: Generate story
    story_acts = generate_story(
        form_data['genre'],
        form_data['ambiance'],
        form_data['keywords'],
        universe_text
    )
    
    # Step 3: Generate title via AI (concise 2-3 words)
    title_prompt = (
        f"Propose a concise, evocative 2-3 word video game title for a {form_data['genre']} "
        f"game with a {form_data['ambiance']} atmosphere. Title only."
    )
    ai_title = query_text_generation(title_prompt, max_tokens=8)
    if ai_title:
        # Keep it short and clean
        title = ai_title.strip().strip('"\'')[:60]
    else:
        title_words = ["Chronicles", "Legends", "Tales", "Echoes", "Shadows"]
        title = f"{random.choice(title_words)} of {form_data['ambiance'].replace('_', ' ').title()}"
    
    # Create the game object
    game = Game.objects.create(
        title=title,
        genre=form_data['genre'],
        ambiance=form_data['ambiance'],
        keywords=form_data['keywords'],
        references=form_data.get('references', ''),
        universe_text=universe_text,
        story_act1=story_acts['act1'],
        story_act2=story_acts['act2'],
        story_act3=story_acts['act3'],
        author=user,
        is_public=True
    )
    
    # Step 4: Generate characters
    characters_data = generate_characters(
        form_data['genre'],
        form_data['ambiance'],
        form_data['keywords'],
        universe_text
    )
    
    for char_data in characters_data:
        Character.objects.create(game=game, **char_data)
    
    # Step 5: Generate locations
    locations_data = generate_locations(
        form_data['genre'],
        form_data['ambiance'],
        form_data['keywords'],
        universe_text
    )
    
    for loc_data in locations_data:
        Location.objects.create(game=game, **loc_data)
    
    # Step 6: Generate presentation
    game.presentation = generate_presentation({
        'title': game.title,
        'genre': game.genre,
        'ambiance': game.ambiance,
        'universe': universe_text
    })
    
    # Step 7: Generate images (character and environment)
    # Using Pollinations.ai - free and fast!
    
    # Character image - use first character
    if characters_data:
        char_image = generate_character_image(characters_data[0], form_data['ambiance'])
        if char_image:
            # Save image to model
            import io
            buffer = io.BytesIO()
            char_image.save(buffer, format='PNG')
            buffer.seek(0)
            game.image_character.save(
                f'{game.id}_character.png',
                ContentFile(buffer.read()),
                save=False
            )
    
    # Environment image - use first location
    if locations_data:
        env_image = generate_environment_image(locations_data[0], form_data['ambiance'])
        if env_image:
            import io
            buffer = io.BytesIO()
            env_image.save(buffer, format='PNG')
            buffer.seek(0)
            game.image_environment.save(
                f'{game.id}_environment.png',
                ContentFile(buffer.read()),
                save=False
            )
    
    game.save()
    
    return game

