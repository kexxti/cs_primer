from functools import total_ordering


@total_ordering
class Vec:
    def __init__(self, *components):
        # TODO unpack
        ...

    def __repr__(self) -> str:
        """ Returns formal representation of a vector """
        pass

    def __eq__(self, value: object) -> bool:
        """ Check whether vectors are the equal """
        pass

    def __lt__(self):
        pass

    def __add__(self, other) -> Vec:
        """ Add two vectors """
        pass

    def __sub__(self, other) -> Vec:
        """ Subtract one vector from another """
        pass

    def __mul__(self, other) -> Vec:
        """ Multiply vector by number """
        pass

    def __rmul__(self, other) -> Vec:
        """ Multiply vector by number """
        pass

    def __neg__(self):
        """ Negate a vector components """
        pass

    def __len__(self):
        pass

    def __getitem__(self, key):
        pass

    def __iter__(self):
        pass

    def magnitude(self, component_norm=abs):
        pass
