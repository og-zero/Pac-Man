# import pygame

# class App():
#     def __init__(self):
#         # recieve from backend  the following data
#         # maze
#         # level
#         # state
#         # score
#         pass
    
#     def run(self):
#         pygame.init()
#         scene = pygame.display.set_mode((0,0), pygame.RESIZABLE)
#         runing = True
        
#         while runing:
#             for event in pygame.event.get():
#                 if event.type == pygame.KEYDOWN:
#                     print("is tyyping")
#                     runing = False
#             scene.fill((70,70,70))
#             pygame.display.flip()
            
# app = App()
# app.run()
        




import pygame

from .screens import MenuScreen
from .screens.level_1 import Level1


class App:
    def __init__(self):
        self.running = True
        self.scene = None
        self.current_screen = None

    def show_level1(self):
        width, height = self.scene.get_size()

        self.current_screen = Level1(
            0, 0, width, height
        )

    def run(self):
        pygame.init()

        self.scene = pygame.display.set_mode(
            (0, 0),
            pygame.RESIZABLE
        )

        pygame.display.set_caption("Pac-Man")

        width, height = self.scene.get_size()

        # Start with the menu
        self.current_screen = MenuScreen(
            0,
            0,
            width,
            height,
            on_play=self.show_level1
        )

        clock = pygame.time.Clock()

        while self.running:

            dt = clock.tick(60) / 1000

            # 1. Handle events
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    self.running = False

                else:
                    self.current_screen.handle_event(event)

            # 2. Update the active screen
            self.current_screen.update(dt)

            # 3. Draw the active screen
            self.current_screen.screen(self.scene)

            # 4. Display everything
            pygame.display.flip()

        pygame.quit()


if __name__ == "__main__":
    app = App()
    app.run()
