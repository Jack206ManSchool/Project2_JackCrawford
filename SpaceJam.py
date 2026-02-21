from direct.showbase.ShowBase import ShowBase
from panda3d.core import SamplerState

import DefensePaths as defensePaths
import SpaceJamClasses as spaceJamClasses

class SpJm(ShowBase):

    def __init__(self):
        ShowBase.__init__(self)

        renderDebugAxis = True

        # Creates Skybox / Universe
        self.Universe = spaceJamClasses.Universe(self.loader, "Assets/Universe/Universe.x", self.render, 
                                 "Universe", "Assets/Universe/UniverseBlue.png", (0, 0, 0), 15000)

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
        
        if renderDebugAxis == True:
            self.DebugAxis = self.drawDebugAxis()

        fullCycle = 60

        for j in range(fullCycle):
            spaceJamClasses.Drone.droneCount += 1
            nickName = "Drone" + str(spaceJamClasses.Drone.droneCount)

            self.drawCloudDefense(self.SpaceStation1, nickName)
            self.drawBaseballSeams(self.Planet1, nickName, j, fullCycle, 2)
            self.drawCircleX(self.Planet4, nickName, j, fullCycle, 3)
            self.drawCircleY(self.Planet5, nickName, j, fullCycle, 1)
            self.drawCircleZ(self.Planet6, nickName, j, fullCycle, 3)
        
        self.accept("1", self.UniverseBlue)
        self.accept("2", self.UniverseGreen)
        self.accept("3", self.UniversePurple)
        self.accept("4", self.UniverseRed)

    def drawDebugAxis(self):
        da = []
        da.append(self.debugCircle((0, 0, 0), (1.0, 1.0, 1.0, 1.0), "DebugCenterAxis"))
        da.extend([[], [], []])
        axis = 250
        for i in range(7):
            da[1].append(self.debugCircle((axis, 0, 0), (1.0, 0.0, 0.0, 1.0), f"DebugXAxis{i}"))
            da[2].append(self.debugCircle((0, axis, 0), (1.0, 1.0, 0.0, 1.0), f"DebugYAxis{i}"))
            da[3].append(self.debugCircle((0, 0, axis), (0.0, 0.0, 1.0, 1.0), f"DebugZAxis{i}"))
            axis += 250
        return da

    def debugCircle(self, pos, color, name):
        dc = spaceJamClasses.Object(self.loader, "Assets/Planets/protoPlanet.x", self.render, 
                               name, "Assets/UI/ReticleIV.jpg", pos, 75)
        dc.modelNode.setColorScale(color)
        return dc

    def drawBaseballSeams(self, centralObject, droneName, step, numSeams, radius = 1):
        unitVec = defensePaths.BaseballSeams(step, numSeams, B = 0.4)
        self.droneify(unitVec, centralObject, droneName, radius)

    def drawCloudDefense(self, centralObject, droneName):
        unitVec = defensePaths.Cloud()
        unitVec.normalize()
        position = unitVec * 500 + centralObject.modelNode.getPos()

        spaceJamClasses.Drone(self.loader, "Assets/DroneDefender/DroneDefender.obj", self.render,
                              droneName, "Assets/DroneDefender/octotoad1_auv.png", position, 10)

    def drawCircleX(self, centralObject, droneName, step, numSeams, radius = 1):
        unitVec = defensePaths.Circle(step, numSeams, 'X')
        self.droneify(unitVec, centralObject, droneName, radius)

    def drawCircleY(self, centralObject, droneName, step, numSeams, radius = 1):
        unitVec = defensePaths.Circle(step, numSeams, 'Y')
        self.droneify(unitVec, centralObject, droneName, radius)
    
    def drawCircleZ(self, centralObject, droneName, step, numSeams, radius = 1):
        unitVec = defensePaths.Circle(step, numSeams, 'Z')
        self.droneify(unitVec, centralObject, droneName, radius)

    def droneify(self, unitV, cenO, dn, rad):
        unitV.normalize()
        position = unitV * rad * 250 + cenO.modelNode.getPos()
        spaceJamClasses.Drone(self.loader, "Assets/DroneDefender/DroneDefender.obj", self.render,
                              dn, "Assets/DroneDefender/octotoad1_auv.png", position, 5)
        
    def UniverseColor(self, color):
        # Loads texture from Assets folder
        tex = self.loader.loadTexture(f"Assets/Universe/Universe{color}.png")
        # Disables texture filtering (for that low-res look!)
        tex.setMagfilter(SamplerState.FT_nearest)
        # Sets object Texture to objTex
        self.Universe.modelNode.setTexture(tex, 1)

    def UniverseBlue(self):
        self.UniverseColor("Blue")

    def UniverseGreen(self):
        self.UniverseColor("Green")

    def UniversePurple(self):
        self.UniverseColor("Purple")

    def UniverseRed(self):
        self.UniverseColor("Red")

# Sets app to SpJm, runs SpJm
app = SpJm()
app.run()
