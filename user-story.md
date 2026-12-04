# Customer Accounts Microservice Capstone Assignment

## Current Question Focus: Question 2

> **Question 2 (1 point) — URL:** Submit the public GitHub URL of the `user-story.md` file, which contains the user story template.
>
> * **Root Directory Format:** `https://github.com/<your-username>/<your-repo-name>/blob/main/user-story.md`
> * **Issue Template Directory Format:** `https://github.com/<your-username>/<your-repo-name>/blob/main/.github/ISSUE_TEMPLATE/user-story.md`
> * **Your Submission URL:** `[Paste your public GitHub URL here]`

### Verification Checklist for Question 2
* [ ] Repository visibility is set to **Public**.
* [ ] Link uses `/blob/main/...` (or `/blob/master/...`) and opens cleanly in an incognito browser window.
* [ ] `user-story.md` contains the complete user story template (*As a... I need... So that...*, Acceptance Criteria, etc.).

---

## Assignment Overview

* **Assignment Type:** Graded
* **Time Limit:** Unlimited (Estimated Time: 60 minutes)
* **Attempts:** Unlimited
* **Total Points:** 50 Points
* **Passing Grade:** 70% (35 Points)

## Instructions

1. Complete all course assignments (labs), ensuring all tasks are committed and pushed to your project's public GitHub repository.
2. Select **Begin the Assignment** to start.
3. Read each question and submit the corresponding URLs, screenshots, or terminal outputs.
4. Select **Submit assignment** once all 33 questions are answered.
5. Review the feedback to evaluate your performance.

## Grading Criteria & Full Submission Checklist

### Sprint 1: Agile Planning & Setup

* [ ] **Task 1 (2 pts) — URL:** Submit the public GitHub URL of the `README.md` file containing the project name details and the updated build status badge after a successful build.
  * **Submission:** `[Insert GitHub URL here]`

* [ ] **Task 2 (1 pt) — URL:** Submit the public GitHub URL of the `user-story.md` file containing the template for user stories.
  * **Submission:** `[Insert GitHub URL here]`

* [ ] **Task 3 (1 pt) — Screenshot:** Submit `planning-userstories-done.jpeg` or `planning-userstories-done.png` listing all user stories in the **New Issues** column on your Kanban board.

* [ ] **Task 4 (1 pt) — Screenshot:** Submit `planning-productbacklog-done.jpeg` or `planning-productbacklog-done.png` listing the user stories under the **Ice Box**.

* [ ] **Task 5 (1 pt) — Screenshot:** Submit `planning-labels-done.jpeg` or `planning-labels-done.png` showing user stories in the **Product Backlog** column labeled as `Technical Debt` or `Enhancement`.

* [ ] **Task 6 (1 pt) — Screenshot:** Submit `planning-kanban-done.jpeg` or `planning-kanban-done.png` showing stories in the **Sprint Backlog** column, each with an estimate and assigned to Sprint 1.

* [ ] **Task 7 (1 pt) — URL:** Submit the public GitHub URL of `setup.cfg` containing configurations for `nosetests`, coverage report, `Flake8`, and `Pylint`.
  * **Submission:** `[Insert GitHub URL here]`

* [ ] **Task 8 (1 pt) — Screenshot:** Submit `rest-techdebt-done.png` or `rest-techdebt-done.jpeg` showing the story *"Setting up the development environment"* moved to the **Done** column.

### RESTful API Development & Testing

* [ ] **Task 9 (1 pt) — Screenshot:** Submit `read-accounts.jpeg` or `read-accounts.png` showing *"Read an account from the service"* moved to the **Done** column.

* [ ] **Task 10 (1 pt) — Screenshot:** Submit `list-accounts.png` or `list-accounts.jpeg` showing *"List all accounts in the service"* moved to the **Done** column.

* [ ] **Task 11 (1 pt) — Screenshot:** Submit `update-accounts.jpeg` or `update-accounts.png` showing *"Update an account in the service"* moved to the **Done** column.

* [ ] **Task 12 (1 pt) — Screenshot:** Submit `delete-accounts.jpeg` or `delete-accounts.png` showing *"Delete an account from the service"* moved to the **Done** column.

* [ ] **Task 13 (2 pts) — Text Output:** Copy and paste the cURL command and output saved in `rest-create-done` demonstrating the **CREATE** function.
  ```
  [Paste rest-create-done content here]
  ```

* [ ] **Task 14 (2 pts) — Text Output:** Copy and paste the cURL command and output saved in `rest-list-done` demonstrating the **LIST** function.
  ```
  [Paste rest-list-done content here]
  ```

* [ ] **Task 15 (2 pts) — Text Output:** Copy and paste the cURL command and output saved in `rest-read-done` demonstrating the **READ** function.
  ```
  [Paste rest-read-done content here]
  ```

* [ ] **Task 16 (2 pts) — Text Output:** Copy and paste the cURL command and output saved in `rest-update-done` demonstrating the **UPDATE** function.
  ```
  [Paste rest-update-done content here]
  ```

* [ ] **Task 17 (2 pts) — Text Output:** Copy and paste the cURL command and output saved in `rest-delete-done` demonstrating the **DELETE** function.
  ```
  [Paste rest-delete-done content here]
  ```

### Sprint 2: Continuous Integration (CI) & Security

* [ ] **Task 18 (1 pt) — Screenshot:** Submit `sprint2-plan.jpeg` or `sprint2-plan.png` showing the two new user stories added under the **Sprint Backlog** for Sprint 2.

* [ ] **Task 19 (2 pts) — Text Output:** Provide the terminal output text saved as `ci-workflow-done` showing GitHub Actions running successfully, including all workflow steps.
  ```
  [Paste ci-workflow-done content here]
  ```

* [ ] **Task 20 (1 pt) — Screenshot:** Submit `ci-kanban-done.jpeg` or `ci-kanban-done.png` showing *"Need the ability to automate continuous integration checks"* moved to the **Done** column.

* [ ] **Task 21 (4 pts) — URL:** Submit the public GitHub URL for `ci-build.yaml` (must include complete YAML configuration, checkout step, linting step after checkout, and `nosetests` unit testing step after linting).
  * **Submission:** `[Insert GitHub URL here]`

* [ ] **Task 22 (1 pt) — URL:** Submit the public GitHub URL of `__init__.py` containing the configuration for Talisman security headers.
  * **Submission:** `[Insert GitHub URL here]`

* [ ] **Task 23 (1 pt) — Text Output:** Submit the output text saved as `security-headers-done` showing `nosetests` and Accounts service tests passing after implementing CORS policies.
  ```
  [Paste security-headers-done content here]
  ```

* [ ] **Task 24 (1 pt) — Screenshot:** Submit `security-kanban-done.jpeg` or `security-kanban-done.png` showing *"Need to add security headers and CORS policies"* moved to the **Done** column.

### Sprint 3: Docker, Kubernetes & Continuous Deployment (CD)

* [ ] **Task 25 (1 pt) — Screenshot:** Submit `sprint3-plan.jpeg` or `sprint3-plan.png` showing the three user stories added to Sprint 3.

* [ ] **Task 26 (1 pt) — JSON Output:** Copy and paste the JSON output saved in `kube-app-output` generated after launching the app on port `8080`.
  ```
  [Paste kube-app-output JSON here]
  ```

* [ ] **Task 27 (1 pt) — Screenshot:** Submit `kube-docker-done.jpeg` or `kube-docker-done.png` showing *"Containerize your microservice using Docker"* moved to the **Done** column.

* [ ] **Task 28 (1 pt) — Screenshot:** Submit `kube-kubernetes-done.jpg` or `kube-kubernetes-done.png` showing *"Deploy your Docker image to Kubernetes"* moved to the **Done** column.

* [ ] **Task 29 (2 pts) — URL:** Submit the public GitHub URL of the `Dockerfile` containing the configuration for building the Docker image.
  * **Submission:** `[Insert GitHub URL here]`

* [ ] **Task 30 (2 pts) — Text Output:** Copy and paste the output saved in `kube-images` showing Docker image details (Name, Tag, Image ID, Created Time, Size).
  ```
  [Paste kube-images content here]
  ```

* [ ] **Task 31 (2 pts) — Text Output:** Submit the deployment details saved as `kube-deploy-accounts` (including deployment, pods, replica sets, and service information).
  ```
  [Paste kube-deploy-accounts content here]
  ```

* [ ] **Task 32 (5 pts) — Log Output:** Copy and paste the complete logs of the Tekton pipeline run from `pipelinerun.txt`.
  ```
  [Paste pipelinerun.txt content here]
  ```

* [ ] **Task 33 (1 pt) — Screenshot:** Submit `cd-pipeline-done.jpeg` or `cd-pipeline-done.png` showing *"Create a CD pipeline to automate deployment to Kubernetes"* moved to the **Done** column.