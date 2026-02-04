"""
Script to populate the database with fake data for testing GET endpoints
"""

from app.db import engine
from app.models.models import User, Project, Experiment, project_cat
from app.utility.hash import get_password_hash
from sqlmodel import Session
from faker import Faker
import random

fake = Faker()

def create_fake_users(session: Session, count: int = 5):
    """Create fake users"""
    users = []
    for i in range(count):
        user = User(
            username=fake.user_name() + str(i),  # Add number to ensure uniqueness
            email=f"user{i}_{fake.email()}",  # Add prefix to ensure uniqueness
            password=get_password_hash("password"),  # Simple password for testing
            is_admin=False,  # First user is admin
            created_at=fake.date_time_between(start_date="-1y", end_date="now")
        )
        session.add(user)
        users.append(user)
    
    session.commit()
    for user in users:
        session.refresh(user)
    
    print(f"Created {len(users)} users")
    return users


def create_fake_projects(session: Session, users: list[User], projects_per_user: int = 3):
    """Create fake projects for users"""
    projects = []
    categories = [cat.value for cat in project_cat]
    
    for user in users:
        for _ in range(random.randint(1, projects_per_user)):
            project = Project(
                name=fake.catch_phrase()[:30],  # Limit to max_length
                description=fake.text(max_nb_chars=200),
                category=random.choice(categories),
                user_id=user.id,
                created_at=fake.date_time_between(
                    start_date=user.created_at, 
                    end_date="now"
                )
            )
            session.add(project)
            projects.append(project)
    
    session.commit()
    for project in projects:
        session.refresh(project)
    
    print(f"Created {len(projects)} projects")
    return projects


def create_fake_experiments(session: Session, projects: list[Project], experiments_per_project: int = 5):
    """Create fake experiments for projects"""
    experiments = []
    
    models = ["ResNet50", "BERT", "GPT-3", "LSTM", "RandomForest", "XGBoost", 
              "VGG16", "AlexNet", "Transformer", "CNN", "RNN", "SVM"]
    
    for project in projects:
        for _ in range(random.randint(1, experiments_per_project)):
            # Generate realistic parameters based on project category
            parameters = {
                "learning_rate": round(random.uniform(0.0001, 0.1), 4),
                "batch_size": random.choice([16, 32, 64, 128, 256]),
                "epochs": random.randint(10, 100),
                "optimizer": random.choice(["Adam", "SGD", "RMSprop", "AdaGrad"]),
                "dropout": round(random.uniform(0.1, 0.5), 2)
            }
            
            # Generate realistic metrics
            metrics = {
                "accuracy": round(random.uniform(0.7, 0.99), 4),
                "loss": round(random.uniform(0.01, 1.5), 4),
                "precision": round(random.uniform(0.7, 0.99), 4),
                "recall": round(random.uniform(0.7, 0.99), 4),
                "f1_score": round(random.uniform(0.7, 0.99), 4),
                "training_time": f"{random.randint(10, 500)} seconds"
            }
            
            experiment = Experiment(
                model=random.choice(models),
                parameters=parameters,
                metrics=metrics,
                project_id=project.id,
                created_at=fake.date_time_between(
                    start_date=project.created_at,
                    end_date="now"
                )
            )
            session.add(experiment)
            experiments.append(experiment)
    
    session.commit()
    for experiment in experiments:
        session.refresh(experiment)
    
    print(f"Created {len(experiments)} experiments")
    return experiments


def populate_database():
    """Main function to populate the database"""
    print("Starting database population...")
    
    with Session(engine) as session:
        # Create fake data
        users = create_fake_users(session, count=5)
        projects = create_fake_projects(session, users, projects_per_user=4)
        experiments = create_fake_experiments(session, projects, experiments_per_project=6)

if __name__ == "__main__":
    populate_database()
