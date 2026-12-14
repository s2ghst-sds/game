#!/usr/bin/python
# -*- coding: utf-8 -*-

from code.Entity import Entity
from abc import abstractmethod


class Player(Entity):

    @abstractmethod
    def move(self):
        pass
