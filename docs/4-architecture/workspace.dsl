
workspace "Lab Equipment Loans" "A system for requesting, managing and tracking university laboratory equipment loans." {

    model {
        student = person "Student" "Browses available equipment and submits loan requests."
        labAssistant = person "Lab Assistant" "Reviews loan requests, approves them and manages equipment issue and return."

        loanSystem = softwareSystem "Lab Equipment Loans" "Manages laboratory equipment, loan requests and equipment returns." {
            webApp = container "Web App" "Provides the interface for students and laboratory assistants." "HTML, CSS, JavaScript" "Browser"
            api = container "API" "Validates loan requests, applies business rules and manages the loan lifecycle." "Python"
            database = container "Database" "Stores students, laboratory assistants, equipment, categories and loan records." "SQLite" "Database"
        }

        universitySignIn = softwareSystem "University Sign-in" "Authenticates users using university accounts." "External"

        student -> webApp "Browses equipment and submits loan requests"
        labAssistant -> webApp "Reviews requests and manages equipment loans"
        webApp -> api "Sends requests and receives results" "JSON/HTTP"
        api -> database "Reads and writes equipment and loan data" "SQL"
        webApp -> universitySignIn "Authenticates users through" "HTTPS"
    }

    views {
        systemContext loanSystem "context" {
            include *
            autolayout tb
        }
        container loanSystem "containers" {
            include *
            autolayout tb
        }
        styles {
            element "Person" {
                shape Person
                background #08427b
                color #ffffff
            }
            element "Software System" {
                background #1168bd
                color #ffffff
            }
            element "External" {
                background #8a8a8a
                color #ffffff
            }
            element "Container" {
                background #438dd5
                color #ffffff
            }
            element "Database" {
                shape Cylinder
            }
            element "Browser" {
                shape WebBrowser
            }
        }
    }
}
