from direct.showbase.ShowBase import ShowBase
from panda3d.core import SamplerState

import DefensePaths as defensePaths
import SpaceJamClasses as spaceJamClasses

class SpJm(ShowBase):

    def __init__(self):
        ShowBase.__init__(self)

        # Creates Skybox / Universe
        self.Universe = spaceJamClasses.Universe(self.loader, "Assets/Universe/Universe.x", self.render, 
                                 "Universe", "Assets/Universe/Universe.png", (0, 0, 0), 15000)

        # Creates Planets 1-6
        self.Planet1 = spaceJamClasses.Planet(self.loader, "Assets/Planets/protoPlanet.x", 
                                              self.render, "Planet1", "Assets/Planets/Planet1.png", 
                                              (5000, 0, 0), 350)
        self.Planet2 = spaceJamClasses.Planet(self.loader, "Assets/Planets/protoPlanet.x", 
                                              self.render, "Planet2", "Assets/Planets/Planet2.png", 
                                              (0, 5000, 0), 450)
        self.Planet3 = spaceJamClasses.Planet(self.loader, "Assets/Planets/protoPlanet.x", 
                                              self.render, "Planet3", "Assets/Planets/Planet3.png", 
                                              (0, 0, 5000), 250)
        self.Planet4 = spaceJamClasses.Planet(self.loader, "Assets/Planets/protoPlanet.x", 
                                              self.render, "Planet4", "Assets/Planets/Planet4.png", 
                                              (-5000, 0, 0), 550)
        self.Planet5 = spaceJamClasses.Planet(self.loader, "Assets/Planets/protoPlanet.x", 
                                              self.render, "Planet5", "Assets/Planets/Planet5.png", 
                                              (0, -5000, 0), 150)
        self.Planet6 = spaceJamClasses.Planet(self.loader, "Assets/Planets/protoPlanet.x", 
                                              self.render, "Planet6", "Assets/Planets/Planet6.png", 
                                              (0, 0, -5000), 650)

        # Creates Space Station
        self.SpaceStation1 = spaceJamClasses.SpaceStation(self.loader, 
                                                        "Assets/Space Station/spaceStation.x", 
                                                        self.render, "Space Station", 
                                                        "Assets/Space Station/SpaceStation1_Dif2.png", 
                                                        (0, 0, 0), 75)
        # Creates Spaceship/Player
        self.Hero = spaceJamClasses.Spaceship(self.loader, 
                                                        "Assets/Spaceships/Dumbledore.x", 
                                                        self.render, "Hero", 
                                                        "Assets/Spaceships/spacejet_C.png", 
                                                        (-1050, -212, -700), 75)
        
        fullCycle = 60

        for j in range(fullCycle):
            spaceJamClasses.Drone.droneCount += 1
            
            #self.drawBaseballSeams(self.Planet1, nickName)
            #self.drawCloudDefense(self.SpaceStation1, nickName, j, fullCycle, 2)


    def drawBaseballSeams(self, centralObject, droneName, step, numSeams, radius = 1):
        unitVec = defensePaths.BaseballSeams(step, numSeams, B = 0.4)
        unitVec.normalize()
        position = unitVec * radius

    def drawCloudDefense(self, centralObject, droneName):
        unitVec = defensePaths.Cloud()
        unitVec.normalize()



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
