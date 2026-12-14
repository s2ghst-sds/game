#!/usr/bin/python
# -*- coding: utf-8 -*-

from abc import ABC, abstractmethod


class Entity(ABC):

    def __init__(self):
        self.name: str = None
        self.surf: Surface = None
        self.rect: Rect = None

    @abstractmethod
    def move(self):
        pass
