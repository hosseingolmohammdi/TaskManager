# Task Manager - CI/CD Pipeline

## 1. Pipeline Diagram

```mermaid
flowchart TD
    A[Developer] --> B[Push Code to GitHub]
    B --> C[Build]
    C --> D[Test]
    D --> E{Tests Passed?}
    E -->|Yes| F[Build Docker Image]
    E -->|No| G[Fix Errors]
    G --> A
    F --> H[Deploy]
```

## 2. Test Stage

The Test stage happens after Build and before Docker Image creation.

In this stage, five test cases are checked:
- Home page
- Create user
- Get users
- Create task
- Get tasks

## 3. Relationship Between Docker and Pipeline

CI/CD Pipeline automates building, testing and deploying the application.

Docker packages the application and its dependencies into an image.

After successful tests, the pipeline builds the Docker image and deploys the application.

## 4. Conclusion

Testing helps find errors.
CI/CD makes software delivery faster.
Docker helps run the application in a consistent environment.