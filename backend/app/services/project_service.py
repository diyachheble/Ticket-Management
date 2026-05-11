import aiohttp
import requests
from typing import Optional, Dict, List, Any
from app.config.settings import get_settings
from app.utils.logger import project_logger


class ProjectService:
    """
    Service for GitHub Projects V2 GraphQL API operations.
    """
    
    GRAPHQL_URL = "https://api.github.com/graphql"
    
    def __init__(self):
        self.settings = get_settings()
        self.headers = self._get_headers()
    
    def _get_headers(self) -> Dict[str, str]:
        """Get headers for GraphQL API requests."""
        return {
            "Authorization": f"Bearer {self.settings.GITHUB_TOKEN}",
            "Content-Type": "application/json"
        }
    
    def execute_graphql(self, query: str, variables: Optional[Dict] = None) -> Optional[Dict]:
        """
        Execute a GraphQL query.
        
        Args:
            query: GraphQL query string
            variables: Query variables
        
        Returns:
            GraphQL response data or None if failed
        """
        try:
            payload = {
                "query": query,
                "variables": variables or {}
            }
            
            response = requests.post(
                self.GRAPHQL_URL,
                json=payload,
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                
                if "errors" in data:
                    error_msgs = [error.get("message", "Unknown error") for error in data["errors"]]
                    project_logger.error(f"GraphQL errors: {error_msgs}")
                    return None
                
                return data.get("data")
            else:
                project_logger.error(f"GraphQL request failed: {response.status_code} - {response.text}")
                return None
        
        except Exception as e:
            project_logger.error(f"Exception executing GraphQL query: {str(e)}")
            return None
    
    async def execute_graphql_async(self, query: str, variables: Optional[Dict] = None) -> Optional[Dict]:
        """Execute a GraphQL query asynchronously."""
        try:
            payload = {
                "query": query,
                "variables": variables or {}
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.GRAPHQL_URL,
                    json=payload,
                    headers=self.headers,
                    timeout=aiohttp.ClientTimeout(total=30)
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        
                        if "errors" in data:
                            error_msgs = [error.get("message", "Unknown error") for error in data["errors"]]
                            project_logger.error(f"GraphQL errors: {error_msgs}")
                            return None
                        
                        return data.get("data")
                    else:
                        text = await response.text()
                        project_logger.error(f"GraphQL request failed: {response.status} - {text}")
                        return None
        
        except Exception as e:
            project_logger.error(f"Exception executing GraphQL query async: {str(e)}")
            return None
    
    def add_issue_to_project(self, issue_id: str, project_id: Optional[str] = None) -> bool:
        """
        Add an issue to a project.
        
        Args:
            issue_id: GitHub issue global node ID
            project_id: Project ID (uses settings if not provided)
        
        Returns:
            True if successful, False otherwise
        """
        project_id = project_id or self.settings.GITHUB_PROJECT_ID
        
        query = """
        mutation AddProjectItem($input: AddProjectV2ItemByIdInput!) {
            addProjectV2ItemById(input: $input) {
                item {
                    id
                }
            }
        }
        """
        
        variables = {
            "input": {
                "projectId": project_id,
                "contentId": issue_id
            }
        }
        
        result = self.execute_graphql(query, variables)
        project_logger.info(f"Issue {issue_id} added to project: {bool(result)}")
        return bool(result)
    
    async def add_issue_to_project_async(self, issue_id: str, project_id: Optional[str] = None) -> bool:
        """Add an issue to a project asynchronously."""
        project_id = project_id or self.settings.GITHUB_PROJECT_ID
        
        query = """
        mutation AddProjectItem($input: AddProjectV2ItemByIdInput!) {
            addProjectV2ItemById(input: $input) {
                item {
                    id
                }
            }
        }
        """
        
        variables = {
            "input": {
                "projectId": project_id,
                "contentId": issue_id
            }
        }
        
        result = await self.execute_graphql_async(query, variables)
        project_logger.info(f"Issue {issue_id} added to project async: {bool(result)}")
        return bool(result)
    
    def update_project_field(
        self,
        item_id: str,
        field_id: str,
        value: str,
        project_id: Optional[str] = None
    ) -> bool:
        """
        Update a project field value for an item.
        
        Args:
            item_id: Project item ID
            field_id: Field ID
            value: Field value (option name or string)
            project_id: Project ID (uses settings if not provided)
        
        Returns:
            True if successful, False otherwise
        """
        project_id = project_id or self.settings.GITHUB_PROJECT_ID
        
        query = """
        mutation UpdateProjectField($input: UpdateProjectV2ItemFieldValueInput!) {
            updateProjectV2ItemFieldValue(input: $input) {
                projectV2Item {
                    id
                }
            }
        }
        """
        
        # Prepare field value based on type
        field_value = {
            "singleSelectOptionValue": value
        }
        
        variables = {
            "input": {
                "projectId": project_id,
                "itemId": item_id,
                "fieldId": field_id,
                "value": field_value
            }
        }
        
        result = self.execute_graphql(query, variables)
        project_logger.info(f"Field {field_id} updated for item {item_id}: {bool(result)}")
        return bool(result)
    
    async def update_project_field_async(
        self,
        item_id: str,
        field_id: str,
        value: str,
        project_id: Optional[str] = None
    ) -> bool:
        """Update a project field value asynchronously."""
        project_id = project_id or self.settings.GITHUB_PROJECT_ID
        
        query = """
        mutation UpdateProjectField($input: UpdateProjectV2ItemFieldValueInput!) {
            updateProjectV2ItemFieldValue(input: $input) {
                projectV2Item {
                    id
                }
            }
        }
        """
        
        field_value = {
            "singleSelectOptionValue": value
        }
        
        variables = {
            "input": {
                "projectId": project_id,
                "itemId": item_id,
                "fieldId": field_id,
                "value": field_value
            }
        }
        
        result = await self.execute_graphql_async(query, variables)
        project_logger.info(f"Field {field_id} updated for item {item_id} async: {bool(result)}")
        return bool(result)
    
    def get_project_fields(self, project_id: Optional[str] = None) -> Optional[List[Dict]]:
        """
        Get all fields of a project.
        
        Returns:
            List of field objects or None if failed
        """
        project_id = project_id or self.settings.GITHUB_PROJECT_ID
        
        query = """
        query GetProjectFields($projectId: ID!) {
            node(id: $projectId) {
                ... on ProjectV2 {
                    fields(first: 20) {
                        edges {
                            node {
                                ... on ProjectV2Field {
                                    id
                                    name
                                }
                                ... on ProjectV2SingleSelectField {
                                    id
                                    name
                                    options {
                                        id
                                        name
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
        """
        
        variables = {"projectId": project_id}
        
        result = self.execute_graphql(query, variables)
        
        if result and "node" in result:
            fields_data = result["node"].get("fields", {}).get("edges", [])
            fields = [edge["node"] for edge in fields_data]
            project_logger.info(f"Retrieved {len(fields)} project fields")
            return fields
        
        return None
    
    def get_field_options(self, field_id: str, project_id: Optional[str] = None) -> Optional[List[Dict]]:
        """
        Get options for a single-select field.
        
        Returns:
            List of option objects or None if failed
        """
        project_id = project_id or self.settings.GITHUB_PROJECT_ID
        
        query = """
        query GetFieldOptions($fieldId: ID!) {
            node(id: $fieldId) {
                ... on ProjectV2SingleSelectField {
                    options {
                        id
                        name
                    }
                }
            }
        }
        """
        
        variables = {"fieldId": field_id}
        
        result = self.execute_graphql(query, variables)
        
        if result and "node" in result:
            options = result["node"].get("options", [])
            project_logger.info(f"Retrieved {len(options)} field options")
            return options
        
        return None
    
    def find_option_id(self, field_id: str, option_name: str, project_id: Optional[str] = None) -> Optional[str]:
        """
        Find the ID of an option by name.
        
        Returns:
            Option ID or None if not found
        """
        options = self.get_field_options(field_id, project_id)
        
        if options:
            for option in options:
                if option.get("name", "").lower() == option_name.lower():
                    return option.get("id")
        
        return None
