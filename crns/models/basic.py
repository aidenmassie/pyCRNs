class ChemicalReactionNetwork():
    # initializes a basic CRN model
    def __init__(self, species=[], reactions=[]):
        # check if species list is actually list type
        if not type(species) is list:
            raise ValueError("Given species parameter '{}' is not of type list".format(species))
        # check if reactions list is actually list type
        if not type(reactions) is list:
            raise ValueError("Given reactions parameter '{}' is not of type list".format(reactions))
        # check if all species in species list are actually species
        try:
            for s in species:
                self.isSpecies(s)
        except ValueError as e:
            raise ValueError('While initializing CRN: {}'.format(e))
        # check if all reactions in reaction list are actually lists of list of ints
        try:
            for r in reactions:
                self.isReaction(r, species)
        except ValueError as e:
            raise ValueError('While initializing CRN: {}'.format(e))

        self.species = species
        self.reactions = reactions

# checks if a given species follows the species format
    def isSpecies(self, species):
        # check if species is str
        if not type(species) is str:
            raise ValueError("'{}' is not of type str for a species".format(species)) 
        return True

    # checks if a given reaction follows the reaction format
    def isReaction(self, reaction, species):
        # check if reaction is actually list of list of ints
        if not (
            type(reaction) is list and
            # is every list in reaction a list of lists?
            all(type(r) is list for r in reaction) and
            # is every list of list in reaction a list of list of ints?
            all(type(s) is int for r in reaction for s in r)
        ):
            raise ValueError("'{}' is not of type list of list of ints for a reaction".format(reaction))
        # check if all reactions contain exactly reactant and product lists
        if not len(reaction) == 2:
            raise ValueError('Reaction does not contain exactly two lists')
        # check if length of all reactants and products list is equal to length of species list
        if not len(species) == len(reaction[0]) == len(reaction[1]):
            raise ValueError('Inequivalent lengths between species lists and reactants/products list')
        # check if all integers in both reactants and products list are non-negative
        if not all(r >= 0 for r in reaction[0]) or not all(p >= 0 for p in reaction[1]):
            raise ValueError('Reaction contains a negative value') 
        return True

    # returns a basic CRN model's species list
    def getSpecies(self):
        return self.species

    # returns a basic CRN model's reaction list
    def getReactions(self):
        return self.reactions

    # adds a species to a basic CRN model's species list
    def addSpecies(self, species):
        # check if species is actually species
        try:
            self.isSpecies(species)
        except ValueError as e:
            raise ValueError('While adding species: {}'.format(e))
        # check if species is already in species set
        if species in self.species:
            raise ValueError('Species is already in species set')
        
        self.species.append(species)
        self.species.sort()
        idx = self.species.index(species)

        for reaction in self.reactions:
            for i in range(2):
                reaction[i].insert(idx,0)

    # adds a reaction to a basic CRN model's reaction list
    def addReaction(self, reaction):
        # check if reaction is actually reaction
        try:
            self.isReaction(reaction, self.species)
        except ValueError as e:
            raise ValueError('While adding reaction: {}'.format(e))
        # check if reaction is already in reaction set
        if reaction in self.reactions:
            raise ValueError('Reaction is already in reaction set')
        
        self.reactions.append(reaction)
        self.reactions.sort()

    # deletes a species from a basic CRN model's species list
    def deleteSpecies(self, species):
        # check if species is actually species
        try:
            self.isSpecies(species)
        except ValueError as e:
            raise ValueError('While deleting species: {}'.format(e))
        # check if species is not in species set
        if not species in self.species:
            raise ValueError('Species is not in species set')
        
        idx = self.species.index(species)
        self.species.pop(idx)

        for reaction in self.reactions:
            for i in range(2):
                reaction[i].pop(idx)
    
    # deletes a reaction from a basic CRN model's reaction list
    def deleteReaction(self, reaction):
        # check if reaction is actually reaction
        try:
            self.isReaction(reaction, self.species)
        except ValueError as e:
            raise ValueError('While deleting reaction: {}'.format(e))
        # check if reaction is not in reaction set
        if not reaction in self.reactions:
            raise ValueError('Reaction is not in reaction set')
        
        idx = self.reactions.index(reaction)
        self.reactions.pop(idx)

    # checks if a given reaction of a basic CRN is applicable to a given configuration
    def isReactionApplicable(self, reaction, configuration):
        # check if reaction is actually reaction
        try:
            self.isReaction(reaction, self.species)
        except ValueError as e:
            raise ValueError('While determining reaction applicability: {}'.format(e))
        # check if reaction is not in reaction set
        if not reaction in self.reactions:
            raise ValueError('Reaction is not in reaction set')

        for idx, s in enumerate(configuration):
            # check for (invalid) negative entries in config
            if s < 0:
                raise ValueError("'{}' is not a valid configuration".format(configuration))
            # check if enough counts of reactant is present in config
            if s < reaction[0][idx]:
                return False

        return True

    # displays a reaction of a basic CRN model under chemical reaction notation
    def reactionNotation(self, reaction):
        # check if reaction is actually reaction
        try:
            self.isReaction(reaction, self.species)
        except ValueError as e:
            raise ValueError('While writing reaction notation: {}'.format(e))
        # check if reaction is not in reaction set
        if not reaction in self.reactions:
            raise ValueError('Reaction is not in reaction set')

        sets = []

        for i in range(2):
            first = True
            set = '0'
            for j, s in enumerate(reaction[i]):
                if s > 0:
                    if set == '0':
                        set = ''
                    set += '{}{}{}'.format('' if first else ' + ', '' if s == 1 else s, self.species[j])

                    if first:
                        first = not first 
            sets.append(set)
            

        string = sets[0] + ' -> ' + sets[1]
        return string