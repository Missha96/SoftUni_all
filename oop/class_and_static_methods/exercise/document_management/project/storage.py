from project.category import Category
from project.document import Document
from project.topic import Topic


class Storage:
    def __init__(self):
        self.categories: list[Category] = []
        self.topics: list[Topic] = []
        self.documents: list[Document] = []

    def add_category(self, category: Category):
        if category not in self.categories:
            self.categories.append(category)

    def add_topic(self, topic: Topic):
        if topic not in self.topics:
            self.topics.append(topic)

    def add_document(self, document: Document):
        if document not in self.documents:
            self.documents.append(document)
    def edit_category(self, category_id: int, new_name: str):
        self.__edit_object(category_id, self.categories, new_name)

    def edit_topic(self, topic_id: int, new_topic: str, new_storage_folder: str):
        self.__edit_object(topic_id, self.topics, new_topic, new_storage_folder)

    def edit_document(self, document_id: int, new_file_name: str):
        self.__edit_object(document_id, self.documents, new_file_name)

    @staticmethod
    def __find_object_by_id(object_id: int, object_collection) -> Topic | Document | Category | None:
        return next((obj for obj in object_collection if obj.id == object_id), None)

    def __edit_object(self, object_id, objects_collection, *args):
        curr_object = self.__find_object_by_id(object_id, objects_collection)
        if curr_object:
            curr_object.edit(*args)
    def __delete_object(self, object_id, objects_collection, *args):
        curr_object = self.__find_object_by_id(object_id, objects_collection)
        if curr_object:
            objects_collection.remove(curr_object)
    def delete_category(self, category_id):
        self.__delete_object(category_id, self.categories)

    def delete_topic(self, topic_id):
        self.__delete_object(topic_id, self.topics)

    def delete_document(self, document_id):
        self.__delete_object(document_id, self.documents)

    def get_document(self, document_id: int):
        curr_document = self.__find_object_by_id(document_id, self.documents)
        if curr_document:
            return curr_document

    def __repr__(self) -> str:
        return "\n".join(str(doc) for doc in self.documents)


