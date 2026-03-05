import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'octofit_tracker.settings')
django.setup()

from octofit_tracker.api.models import User, Team, Activity, Workout, Leaderboard

def run():
    # Clear existing data
    User.objects.all().delete()
    Team.objects.all().delete()
    Activity.objects.all().delete()
    Workout.objects.all().delete()
    Leaderboard.objects.all().delete()

    # Teams
    marvel = Team.objects.create(name='Marvel', description='Marvel Team')
    dc = Team.objects.create(name='DC', description='DC Team')

    # Users
    user1 = User.objects.create(email='tony@stark.com', name='Tony Stark', team=marvel.name)
    user2 = User.objects.create(email='clark@kent.com', name='Clark Kent', team=dc.name)

    # Activities
    Activity.objects.create(user=user1, type='run', duration=30, date='2024-01-01')
    Activity.objects.create(user=user2, type='swim', duration=45, date='2024-01-02')

    # Workouts
    Workout.objects.create(name='Pushups', description='Do pushups', difficulty='easy')
    Workout.objects.create(name='Sprints', description='Sprint fast', difficulty='hard')

    # Leaderboard
    Leaderboard.objects.create(user=user1, score=100, rank=1)
    Leaderboard.objects.create(user=user2, score=80, rank=2)

    print('Database populated with test data.')

if __name__ == '__main__':
    run()
