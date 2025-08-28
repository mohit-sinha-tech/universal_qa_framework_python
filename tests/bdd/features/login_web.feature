@bdd @web
Feature: Web login
  As a user
  I want to log in
  So that I can access my dashboard

  Scenario: Successful login
    Given I open the login page
    When I log in with "tom" and "supersecret"
    Then I should see a greeting
