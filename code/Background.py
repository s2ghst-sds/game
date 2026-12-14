#!/usr/bin/python
# -*- coding: utf-8 -*-

from Entity import Entity
from abc import abstractmethod


class Background(Entity):

    @abstractmethod
    def move(self):
        pass
