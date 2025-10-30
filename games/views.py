from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from .models import Game, Favorite
from .forms import GameCreationForm, GameVisibilityForm
from .services import create_complete_game


def home(request):
    """Home page showing all public games"""
    games = Game.objects.filter(is_public=True).select_related('author')
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        games = games.filter(
            Q(title__icontains=search_query) |
            Q(genre__icontains=search_query) |
            Q(keywords__icontains=search_query)
        )
    
    context = {
        'games': games,
        'search_query': search_query
    }
    return render(request, 'games/home.html', context)


@login_required
def dashboard(request):
    """User dashboard showing their own games"""
    games = Game.objects.filter(author=request.user)
    
    context = {
        'games': games
    }
    return render(request, 'games/dashboard.html', context)


@login_required
def create_game(request):
    """Create a new game concept"""
    if request.method == 'POST':
        form = GameCreationForm(request.POST)
        if form.is_valid():
            try:
                # Generate the complete game
                game = create_complete_game(
                    user=request.user,
                    form_data=form.cleaned_data,
                    explore_mode=False
                )
                messages.success(request, f'Jeu "{game.title}" créé avec succès!')
                return redirect('games:detail', pk=game.pk)
            except Exception as e:
                messages.error(request, f'Erreur lors de la génération: {str(e)}')
        else:
            messages.error(request, 'Veuillez corriger les erreurs du formulaire.')
    else:
        form = GameCreationForm()
    
    context = {
        'form': form
    }
    return render(request, 'games/create.html', context)


@login_required
def explore(request):
    """Explore mode - random game generation"""
    if request.method == 'POST':
        try:
            # Generate a random game
            game = create_complete_game(
                user=request.user,
                form_data={},
                explore_mode=True
            )
            messages.success(request, f'Jeu aléatoire "{game.title}" généré!')
            return redirect('games:detail', pk=game.pk)
        except Exception as e:
            messages.error(request, f'Erreur lors de la génération: {str(e)}')
    
    return render(request, 'games/explore.html')


def game_detail(request, pk):
    """Game detail page"""
    game = get_object_or_404(Game, pk=pk)
    
    # Check permissions
    if not game.is_public and game.author != request.user:
        messages.error(request, 'Ce jeu est privé.')
        return redirect('games:home')
    
    # Check if user has favorited this game
    is_favorited = False
    if request.user.is_authenticated:
        is_favorited = Favorite.objects.filter(user=request.user, game=game).exists()
    
    # Get related objects
    characters = game.characters.all()
    locations = game.locations.all()
    
    context = {
        'game': game,
        'characters': characters,
        'locations': locations,
        'is_favorited': is_favorited,
        'is_owner': request.user == game.author if request.user.is_authenticated else False
    }
    return render(request, 'games/detail.html', context)


@login_required
def toggle_favorite(request, pk):
    """Toggle favorite status for a game (AJAX endpoint)"""
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    game = get_object_or_404(Game, pk=pk)
    
    # Toggle favorite
    favorite, created = Favorite.objects.get_or_create(user=request.user, game=game)
    
    if not created:
        # Already favorited, so remove it
        favorite.delete()
        is_favorited = False
        message = 'Retiré des favoris'
    else:
        is_favorited = True
        message = 'Ajouté aux favoris'
    
    return JsonResponse({
        'success': True,
        'is_favorited': is_favorited,
        'message': message
    })


@login_required
def favorites(request):
    """User's favorite games"""
    favorite_games = Game.objects.filter(
        favorited_by__user=request.user,
    ).filter(
        Q(is_public=True) | Q(author=request.user)
    ).select_related('author')
    
    context = {
        'games': favorite_games
    }
    return render(request, 'games/favorites.html', context)


@login_required
def toggle_visibility(request, pk):
    """Toggle game public/private status"""
    game = get_object_or_404(Game, pk=pk, author=request.user)
    
    if request.method == 'POST':
        game.is_public = not game.is_public
        game.save()
        
        status = "public" if game.is_public else "privé"
        messages.success(request, f'Jeu "{game.title}" est maintenant {status}.')
        
        return redirect('games:detail', pk=game.pk)
    
    return redirect('games:dashboard')


@login_required
def delete_game(request, pk):
    """Delete a game"""
    game = get_object_or_404(Game, pk=pk, author=request.user)
    
    if request.method == 'POST':
        title = game.title
        game.delete()
        messages.success(request, f'Jeu "{title}" supprimé avec succès.')
        return redirect('games:dashboard')
    
    return redirect('games:detail', pk=game.pk)
