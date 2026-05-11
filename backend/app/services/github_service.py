import aiohttp
import asyncio
import requests
from typing import Optional, Dict, List
from app.config.settings import get_settings
from app.utils.logger import github_logger


class GitHubService:
    """
    Service for GitHub REST API operations.
    """
    
    BASE_URL = "https://api.github.com"
    
    def __init__(self):
        self.settings = get_settings()
        self.headers = self._get_headers()
    
    def _get_headers(self) -> Dict[str, str]:
        """Get headers for GitHub API requests."""
        return {
            "Authorization": f"Bearer {self.settings.GITHUB_TOKEN}",
            "Accept": "application/vnd.github.v3+json",
            "Content-Type": "application/json"
        }
    
    def create_issue(
        self,
        title: str,
        body: str,
        assignees: Optional[List[str]] = None,
        labels: Optional[List[str]] = None
    ) -> Optional[Dict]:
        """
        Create a GitHub issue.
        
        Args:
            title: Issue title
            body: Issue description/body
            assignees: List of GitHub usernames to assign
            labels: List of labels to add
        
        Returns:
            Issue data or None if failed
        """
        try:
            self.last_error = None
            url = f"{self.BASE_URL}/repos/{self.settings.GITHUB_OWNER}/{self.settings.GITHUB_REPO}/issues"
            
            payload = {
                "title": title,
                "body": body or ""
            }
            
            if assignees:
                payload["assignees"] = assignees
            
            if labels:
                payload["labels"] = labels
            
            response = requests.post(url, json=payload, headers=self.headers, timeout=30)
            
            if response.status_code in [200, 201]:
                issue_data = response.json()
                github_logger.info(f"Issue created: #{issue_data['number']} - {title}")
                return issue_data
            else:
                error_msg = f"Failed to create issue: {response.status_code} - {response.text}"
                github_logger.error(error_msg)
                self.last_error = error_msg
                return None
        
        except Exception as e:
            error_msg = f"Exception creating issue: {str(e)}"
            github_logger.error(error_msg)
            self.last_error = error_msg
            return None
    
    async def create_issue_async(
        self,
        title: str,
        body: str,
        assignees: Optional[List[str]] = None,
        labels: Optional[List[str]] = None
    ) -> tuple[Optional[Dict], Optional[str]]:
        """
        Create a GitHub issue asynchronously.
        """
        try:
            url = f"{self.BASE_URL}/repos/{self.settings.GITHUB_OWNER}/{self.settings.GITHUB_REPO}/issues"
            
            payload = {
                "title": title,
                "body": body or ""
            }
            
            if assignees:
                payload["assignees"] = assignees
            
            if labels:
                payload["labels"] = labels
            
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    url,
                    json=payload,
                    headers=self.headers,
                    timeout=aiohttp.ClientTimeout(total=30)
                ) as response:
                    if response.status in [200, 201]:
                        issue_data = await response.json()
                        github_logger.info(f"Issue created async: #{issue_data['number']} - {title}")
                        return issue_data, None
                    else:
                        text = await response.text()
                        error_msg = f"Failed to create issue async: {response.status} - {text}"
                        github_logger.error(error_msg)
                        return None, error_msg
        
        except Exception as e:
            error_msg = f"Exception creating issue async: {str(e)}"
            github_logger.error(error_msg)
            return None, error_msg
    
    def get_issue(self, issue_number: int) -> Optional[Dict]:
        """Get a GitHub issue by number."""
        try:
            url = f"{self.BASE_URL}/repos/{self.settings.GITHUB_OWNER}/{self.settings.GITHUB_REPO}/issues/{issue_number}"
            response = requests.get(url, headers=self.headers, timeout=30)
            
            if response.status_code == 200:
                return response.json()
            else:
                github_logger.error(f"Failed to get issue: {response.status_code}")
                return None
        
        except Exception as e:
            github_logger.error(f"Exception getting issue: {str(e)}")
            return None
    
    def update_issue(
        self,
        issue_number: int,
        title: Optional[str] = None,
        body: Optional[str] = None,
        assignees: Optional[List[str]] = None,
        labels: Optional[List[str]] = None,
        state: Optional[str] = None
    ) -> Optional[Dict]:
        """
        Update a GitHub issue.
        """
        try:
            url = f"{self.BASE_URL}/repos/{self.settings.GITHUB_OWNER}/{self.settings.GITHUB_REPO}/issues/{issue_number}"
            
            payload = {}
            if title:
                payload["title"] = title
            if body:
                payload["body"] = body
            if assignees is not None:
                payload["assignees"] = assignees
            if labels is not None:
                payload["labels"] = labels
            if state:
                payload["state"] = state
            
            response = requests.patch(url, json=payload, headers=self.headers, timeout=30)
            
            if response.status_code == 200:
                github_logger.info(f"Issue updated: #{issue_number}")
                return response.json()
            else:
                github_logger.error(f"Failed to update issue: {response.status_code}")
                return None
        
        except Exception as e:
            github_logger.error(f"Exception updating issue: {str(e)}")
            return None
    
    def add_issue_comment(self, issue_number: int, body: str) -> Optional[Dict]:
        """Add a comment to a GitHub issue."""
        try:
            url = f"{self.BASE_URL}/repos/{self.settings.GITHUB_OWNER}/{self.settings.GITHUB_REPO}/issues/{issue_number}/comments"
            
            response = requests.post(
                url,
                json={"body": body},
                headers=self.headers,
                timeout=30
            )
            
            if response.status_code in [200, 201]:
                github_logger.info(f"Comment added to issue #{issue_number}")
                return response.json()
            else:
                github_logger.error(f"Failed to add comment: {response.status_code}")
                return None
        
        except Exception as e:
            github_logger.error(f"Exception adding comment: {str(e)}")
            return None
    
    def validate_assignees(self, assignees: List[str]) -> Dict[str, bool]:
        """
        Validate GitHub usernames.
        
        Returns:
            Dictionary with username as key and validity as value
        """
        results = {}
        
        for username in assignees:
            try:
                url = f"{self.BASE_URL}/users/{username}"
                response = requests.get(url, headers=self.headers, timeout=30)
                results[username] = response.status_code == 200
            except Exception as e:
                github_logger.error(f"Failed to validate user {username}: {str(e)}")
                results[username] = False
        
        return results
    
    async def validate_assignees_async(self, assignees: List[str]) -> Dict[str, bool]:
        """Validate GitHub usernames asynchronously."""
        results = {}
        
        async def check_user(session: aiohttp.ClientSession, username: str):
            try:
                url = f"{self.BASE_URL}/users/{username}"
                async with session.get(
                    url,
                    headers=self.headers,
                    timeout=aiohttp.ClientTimeout(total=30)
                ) as response:
                    results[username] = response.status == 200
            except Exception as e:
                github_logger.error(f"Failed to validate user {username}: {str(e)}")
                results[username] = False
        
        async with aiohttp.ClientSession() as session:
            await asyncio.gather(*[check_user(session, username) for username in assignees])
        
        return results
