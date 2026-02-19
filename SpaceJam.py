from direct.showbase.ShowBase import ShowBase
from panda3d.core import SamplerState

class SpJm(ShowBase):

    def __init__(self):
        ShowBase.__init__(self)

        # Creates a Dictionary to place added nodes
        self.objects = {"planets": [], "other": []}

        # Creates Skybox
        self.createObject("other", [0, 0, 0], 15000, "Universe/Universe.png", "Universe/Universe.x")

        # Creates Planets 1-6
        self.createPlanet([5000, 0, 0], 350, "Planet1.png")
        self.createPlanet([0, 5000, 0], 450, "Planet2.png")
        self.createPlanet([0, 0, 5000], 250, "Planet3.png")
        self.createPlanet([-5000, 0, 0], 550, "Planet4.png")
        self.createPlanet([0, -5000, 0], 150, "Planet5.png")
        self.createPlanet([0, 0, -5000], 150, "Planet6.png")

        # Creates Space Station
        self.createObject("other", [0, 0, 0], 75, "Space Station/SpaceStation1_Dif2.png", "Space Station/spaceStation.x")

        # Creates Spaceship/Player
        self.createObject("other", [-1050, -212, -700], 75, "Spaceships/spacejet_c.png", "Spaceships/Dumbledore.x")


    def createPlanet(self, pos: list, scale: int, texture: str):
        """ 
        Creates a planet! \n
        Position in World, Object Scale, Texture Path
        """
        # Runs create object with special planet parameters
        self.createObject("planets", pos, scale, f"Planets/{texture}", "Planets/protoPlanet.x")


    def createObject(self, group: str, pos: list, scale: int, texture: str, model: str):
        """ 
        Creates an object! \n
        Group in Objects Dictionary, Position in World, Object Scale, Texture Path, Model Path
        """

        # Creates object and gives it a model.
        self.objects[group].append(self.loader.loadModel(f"./Assets/{model}"))

        # Adds object to renderer
        self.objects[group][-1].reparentTo(self.render)
        
        # Loads texture from Assets folder
        objTex = self.loader.loadTexture(f"./Assets/{texture}")
        
        # Disables texture filtering (for that low-res look!)
        objTex.setMagfilter(SamplerState.FT_nearest)
        
        # Sets object Texture to objTex
        self.objects[group][-1].setTexture(objTex, 1)

        # Sets Object Position
        self.objects[group][-1].setPos(pos[0], pos[1], pos[2])
        
        # Sets Object Scale
        self.objects[group][-1].setScale(scale)

# Sets app to SpJm, runs SpJm
app = SpJm()
app.run()
