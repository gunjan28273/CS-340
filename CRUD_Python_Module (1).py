
# CS-340 Project One
# CRUD Python Module
# Author: Gunjan Patel

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """CRUD operations for the AAC animals collection."""

    def __init__(self, username="aacuser", password=None):
        """Initialize the MongoDB database connection."""

        if not password:
            raise ValueError("MongoDB password is required.")

        # Configure the MongoDB connection.
        self.client = MongoClient(
            host="localhost",
            port=27017,
            username=username,
            password=password,
            authSource="aac",
            serverSelectionTimeoutMS=5000
        )

        # Select the database and collection.
        self.database = self.client["aac"]
        self.collection = self.database["animals"]

        # Verify the database connection and credentials.
        self.client.admin.command("ping")

    def create(self, data):
        """Insert a document and return True if successful."""

        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data.copy())
            return result.acknowledged

        except (PyMongoError, TypeError, ValueError) as error:
            print("Create error:", error)
            return False

    def read(self, query):
        """Find matching documents and return them as a list."""

        if not isinstance(query, dict):
            return []

        try:
            # Convert the MongoDB cursor into a Python list.
            cursor = self.collection.find(query)
            return list(cursor)

        except (PyMongoError, TypeError, ValueError) as error:
            print("Read error:", error)
            return []

    def update(self, query, data):
        """Update matching documents and return the modified count."""

        if not isinstance(query, dict) or not query:
            return 0

        if not isinstance(data, dict) or not data:
            return 0

        try:
            # Use $set to modify the specified document fields.
            result = self.collection.update_many(
                query,
                {"$set": data}
            )

            return result.modified_count

        except (PyMongoError, TypeError, ValueError) as error:
            print("Update error:", error)
            return 0

    def delete(self, query):
        """Delete matching documents and return the deleted count."""

        if not isinstance(query, dict) or not query:
            return 0

        try:
            # Remove documents matching the supplied query.
            result = self.collection.delete_many(query)
            return result.deleted_count

        except (PyMongoError, TypeError, ValueError) as error:
            print("Delete error:", error)
            return 0
