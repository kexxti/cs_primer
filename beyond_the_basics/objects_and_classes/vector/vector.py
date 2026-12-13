from math import sqrt


class Vec:
    def __init__(self, *components):
        #unpack
        self.components = components
        self.size = len(components)

    def __repr__(self) -> str:
        """ Returns formal representation of a vector """
        return f"Vec({', '.join(map(repr, self.components))})"

    def __eq__(self, value: object) -> bool:
        """ Check whether vectors are the equal """
        if (not isinstance(value, Vec)):
            return NotImplemented
        if (not isinstance(value, Vec)):
            raise(NotImplementedError("Class supports only Vec compare"))
        
        return self.components == value.components
    
    def __add__(self, other) -> Vec:
        """ Add two vectors """
        if (not isinstance(other, Vec)):
            return NotImplemented
        if (self.size != len(other)):
            raise(ValueError(f"len1: {len(self.components)} != len2: {len(other)}"))
        result = [self.components[i] + other.components[i] 
                          for i in range(len(self.components))]
        return Vec(*result)

    def __sub__(self, other) -> Vec:
        """ Subtract one vector from another """
        if (not isinstance(other, Vec)):
            return NotImplemented
        if (self.size != len(other)):
            raise(ValueError(f"len1: {len(self.components)} != len2: {len(other)}"))
        
        result = [self.components[i] + (- other.components[i]) 
                  for i in range(len(self.components))]
        return Vec(*result)

    def __mul__(self, other) -> Vec:
        """ Multiply vector by number """
        if isinstance(other, Vec):
            return NotImplemented
        return Vec(*(other * comp for comp in self.components))

    def __rmul__(self, other) -> Vec:
        """ Multiply number by vector """
        
        return self.__mul__(other)

    def __neg__(self):
        """ Negate a vector components """
        return Vec(*(-c for c in self.components))

    def __len__(self):
        return len(self.components)

    def __getitem__(self, key):
        return self.components[key]

    def __iter__(self):
        return iter(self.components)

    def magnitude(self, component_norm=abs):
        return sqrt(sum(component_norm(c) ** 2 for c in self.components))
