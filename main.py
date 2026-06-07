import sys
import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from shot import Shot
from asteroid import Asteroid
from asteroidfield import AsteroidField


def main():
	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")
	# creation of the groups
	pygame.init() 	
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()
	Player.containers = (updatable, drawable)
	Shot.containers = (shots, updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	AsteroidField.containers = (updatable)
	clock = pygame.time.Clock()
	dt = 0.0
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	ship = Player( SCREEN_WIDTH / 2,  SCREEN_HEIGHT / 2)
	asteroidfield = AsteroidField() 
	while True:
		log_state()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return
		updatable.update(dt)
		for astroid in asteroids:
			if astroid.collides_with(ship):
				log_event("player_hit")
				print("Game over!")
				sys.exit()
			for shot in shots:
				if astroid.collides_with(shot):
					log_event("asteroid_shot")
					astroid.split()
					shot.kill()
		screen.fill("black")
		for sprites in drawable:
			sprites.draw(screen)
		pygame.display.flip()
		dt = clock.tick(60) /1000
		pass

if __name__ == "__main__":
	main()