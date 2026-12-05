"""Reusable MongoDB CRUD operations for Grazioso Salvare."""

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """Manage animal shelter records using MongoDB."""

    def __init__(self, username, password):
        """Initialize the authenticated MongoDB connection."""
        self.client = MongoClient(
            host="localhost",
            port=27017,
            username=username,
            password=password,
            authSource="admin",
            serverSelectionTimeoutMS=5000
        )

        self.database = self.client["aac"]
        self.collection = self.database["animals"]

    def create(self, data):
        """Insert one document and return True if successful."""
        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Create error: {error}")
            return False

    def read(self, query):
        """Find matching documents and return them as a list."""
        if not isinstance(query, dict):
            return []

        try:
            return list(self.collection.find(query))
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Read error: {error}")
            return []

    def update(self, query, new_values):
        """Update matching documents and return the modified count."""
        if (
            not isinstance(query, dict)
            or not query
            or not isinstance(new_values, dict)
            or not new_values
        ):
            return 0

        try:
            result = self.collection.update_many(
                query,
                {"$set": new_values}
            )
            return result.modified_count
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Update error: {error}")
            return 0

    def delete(self, query):
        """Delete matching documents and return the deleted count."""
        if not isinstance(query, dict) or not query:
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Delete error: {error}")
            return 0

    def close(self):
        """Close the MongoDB client connection."""
        self.client.close()
