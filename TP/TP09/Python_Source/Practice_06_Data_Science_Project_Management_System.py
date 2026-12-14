# CHHEAN Ravy | e20241154 | I3-AMS
# TP 9 | Practice 6 — Data Science Project Management System

class Researcher:
    def __init__(self, name, researcher_id):
        self.name = name
        self.researcher_id = researcher_id

class Dataset:
    def __init__(self, name, file_path, records):
        self.name = name
        self.file_path = file_path
        self.records = records

class Experiment:
    def __init__(self, experiment_name, model_name):
        self.experiment_name = experiment_name
        self.model_name = model_name

class DataScienceProject:
    def __init__(self, project_name):
        self.project_name = project_name
        self.researchers = []
        self.datasets = []
        self.experiments = []

    def add_researcher(self, researcher):
        self.researchers.append(researcher)

    def add_dataset(self, dataset):
        self.datasets.append(dataset)

    def add_experiment(self, experiment_name, model_name):
        experiment = Experiment(experiment_name, model_name)
        self.experiments.append(experiment)
        return experiment

    def show_project_summary(self):
        print("Project:", self.project_name)
        print("\nResearchers:")
        for researcher in self.researchers:
            print(researcher.researcher_id, researcher.name)
        print("\nDatasets:")
        for dataset in self.datasets:
            print(f"{dataset.name} | {dataset.file_path} | {dataset.records} records")
        print("\nExperiments:")
        for experiment in self.experiments:
            print(f"{experiment.experiment_name} | {experiment.model_name}")

project = DataScienceProject("Electricity Consumption Analysis")
r1 = Researcher("Dara", "R001")
r2 = Researcher("Sokha", "R002")
dataset = Dataset("Electricity Dataset", "electricity.csv", 1000)
project.add_researcher(r1)
project.add_researcher(r2)
project.add_dataset(dataset)
exp1 = project.add_experiment("Experiment 1", "Linear Regression")
exp2 = project.add_experiment("Experiment 2", "Decision Tree")
project.show_project_summary()
assert project.researchers == [r1,r2]
assert project.datasets == [dataset]
assert project.experiments == [exp1,exp2]
