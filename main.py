class RecommendationSystem:
    def __init__(self):
        self.users = {}
        self.items = {}

    def add_user(self, user_id, preferences):
        self.users[user_id] = preferences

    def add_item(self, item_id, features):
        self.items[item_id] = features

    def calculate_similarity(self, user1, user2):
        similarity = 0
        for item in self.users[user1]:
            if item in self.users[user2]:
                similarity += 1
        return similarity

    def recommend(self, user_id, num_recommendations):
        similarities = {}
        for other_user in self.users:
            if other_user != user_id:
                similarity = self.calculate_similarity(user_id, other_user)
                similarities[other_user] = similarity
        similarities = sorted(similarities.items(), key=lambda x: x[1], reverse=True)
        recommended_items = []
        for similar_user in similarities:
            for item in self.users[similar_user[0]]:
                if item not in self.users[user_id]:
                    recommended_items.append(item)
        return recommended_items[:num_recommendations]

    def train_model(self, data):
        for user_id, preferences in data.items():
            self.add_user(user_id, preferences)

    def evaluate_model(self, test_data):
        precision = 0
        recall = 0
        for user_id, preferences in test_data.items():
            recommended_items = self.recommend(user_id, len(preferences))
            precision += len(set(recommended_items) & set(preferences)) / len(recommended_items)
            recall += len(set(recommended_items) & set(preferences)) / len(preferences)
        precision /= len(test_data)
        recall /= len(test_data)
        return precision, recall

class MovieLens:
    def __init__(self):
        self.movies = {}
        self.users = {}

    def add_movie(self, movie_id, title, genre):
        self.movies[movie_id] = {'title': title, 'genre': genre}

    def add_user_rating(self, user_id, movie_id, rating):
        if user_id not in self.users:
            self.users[user_id] = {}
        self.users[user_id][movie_id] = rating

    def get_user_ratings(self, user_id):
        return self.users[user_id]

    def get_movie_ratings(self, movie_id):
        ratings = []
        for user_id, user_ratings in self.users.items():
            if movie_id in user_ratings:
                ratings.append(user_ratings[movie_id])
        return ratings

movie_lens = MovieLens()
movie_lens.add_movie(1, 'Movie 1', 'Action')
movie_lens.add_movie(2, 'Movie 2', 'Comedy')
movie_lens.add_user_rating(1, 1, 5)
movie_lens.add_user_rating(1, 2, 4)
movie_lens.add_user_rating(2, 1, 3)
movie_lens.add_user_rating(2, 2, 5)

recommendation_system = RecommendationSystem()
recommendation_system.add_user(1, [1, 2])
recommendation_system.add_user(2, [1, 2])
recommendation_system.add_item(1, ['Action'])
recommendation_system.add_item(2, ['Comedy'])

print(recommendation_system.recommend(1, 2))
print(movie_lens.get_user_ratings(1))
print(movie_lens.get_movie_ratings(1))

data = {1: [1, 2], 2: [1, 2]}
recommendation_system.train_model(data)
test_data = {1: [1, 2], 2: [1, 2]}
precision, recall = recommendation_system.evaluate_model(test_data)
print(precision, recall)