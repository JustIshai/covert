local RS = game:GetService("ReplicatedStorage")
local event = RS:ReplicatedStorage
local Text = script.parent.didididi

event.OnClientFire:Connect(function(name)
Text = name
end)
