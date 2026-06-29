from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.model_post import Post
from app.models.model_departamento import Departamento
from app.auth.decorations import roles_required
from app.auth.roles import *